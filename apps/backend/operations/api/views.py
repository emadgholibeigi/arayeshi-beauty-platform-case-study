from __future__ import annotations

import hmac
import json
from typing import Any

from django.db.models import F, Q
from django.http import StreamingHttpResponse
from django.utils import timezone
from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import OpenApiParameter, extend_schema
from rest_framework import status
from rest_framework.exceptions import NotFound, PermissionDenied, ValidationError
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from catalog.models import SKU
from commerce.models import Order, SellerOrder
from core.crypto import decrypt_text, stable_hash
from iam.models import User
from iam.policies import evaluate_access
from marketplace.models import SellerMember
from operations.extensions import (
    ExtensionError,
    create_narration_request,
    create_research_job,
    provider_health_projection,
    recommendation_feed,
    record_behavior,
    subscribe,
)
from operations.models import (
    AIConversation,
    AIEvaluationRun,
    AIModelAlias,
    AIPolicy,
    AIProviderProfile,
    AIResearchJob,
    AIToolCall,
    Carrier,
    ConfigurationRevision,
    Consultation,
    FeatureFlag,
    FinancialJournal,
    FulfillmentPackage,
    GovernedExport,
    KnowledgeArticle,
    KnowledgeChunk,
    LoyaltyAccount,
    MarketingPreference,
    NarrationScriptRevision,
    PaymentDispute,
    ProductAudioAsset,
    ProductNarrationRequest,
    Refund,
    ReleaseReadiness,
    RequirementEvidence,
    ReturnCase,
    ReturnDispute,
    RiskCase,
    SellerStatement,
    Settlement,
    Shipment,
    SourcingRequest,
    Subscription,
    SubscriptionPlan,
    SupportTicket,
    WalletAccount,
)
from operations.services import (
    OperationsError,
    add_support_message,
    apply_carrier_event,
    approve_governed_export,
    approve_refund,
    approve_settlement,
    ask_assistant,
    cancel_consultation,
    carrier_signature,
    carrier_webhook_secret,
    change_feature_flag,
    complete_refund,
    confirm_ai_tool,
    create_fulfillment_package,
    create_return_case,
    create_settlement,
    create_shipment,
    create_sourcing_request,
    create_support_ticket,
    delete_ai_conversation,
    draft_ai_tool,
    inspect_return,
    live_sku_facts,
    open_return_dispute,
    operations_dashboard,
    pay_settlement,
    record_analytics_event,
    request_governed_export,
    request_refund,
    reschedule_consultation,
    resolve_return_dispute,
    rollback_feature_flag,
    run_ai_evaluation,
    schedule_consultation,
    set_marketing_preference,
    sourcing_suggestions,
    start_impersonation,
    submit_risk_appeal,
    transition_sourcing,
    transition_support_ticket,
)

from .permissions import HasAnyOperationPermission
from .serializers import (
    AIProviderInputSerializer,
    AIResearchInputSerializer,
    AnalyticsInputSerializer,
    ApprovalInputSerializer,
    AssistantInputSerializer,
    BehaviorEventInputSerializer,
    CarrierEventInputSerializer,
    ConsultationChangeInputSerializer,
    ConsultationInputSerializer,
    FeatureFlagInputSerializer,
    FeatureFlagRollbackInputSerializer,
    GenericOutputSerializer,
    GovernedExportInputSerializer,
    ImpersonationInputSerializer,
    InspectionInputSerializer,
    MarketingPreferenceInputSerializer,
    NarrationRequestInputSerializer,
    NarrationScriptInputSerializer,
    PackageInputSerializer,
    ProductAudioPublishInputSerializer,
    RealtimeSessionInputSerializer,
    ReturnDisputeInputSerializer,
    ReturnDisputeResolutionSerializer,
    ReturnInputSerializer,
    RiskAppealInputSerializer,
    SettlementInputSerializer,
    ShipmentInputSerializer,
    SourcingInputSerializer,
    SourcingTransitionInputSerializer,
    SubscriptionInputSerializer,
    TicketInputSerializer,
    TicketMessageInputSerializer,
    TicketTransitionInputSerializer,
    ToolDraftInputSerializer,
)

SESSION_PARAMETER = OpenApiParameter(
    "X-Assistant-Session", str, OpenApiParameter.HEADER, required=True
)
IDEMPOTENCY_PARAMETER = OpenApiParameter(
    "Idempotency-Key", str, OpenApiParameter.HEADER, required=True
)
CARRIER_SIGNATURE_PARAMETER = OpenApiParameter(
    "X-Carrier-Signature", str, OpenApiParameter.HEADER, required=True
)


def call(command: Any, **kwargs: Any) -> Any:
    try:
        return command(**kwargs)
    except OperationsError as error:
        detail: dict[str, Any] = {"code": error.code, "message": str(error)}
        if error.details is not None:
            detail["details"] = error.details
        raise ValidationError(detail) from error


def call_extension(command: Any, **kwargs: Any) -> Any:
    try:
        return command(**kwargs)
    except ExtensionError as error:
        raise ValidationError({"code": error.code, "message": str(error)}) from error


def order_for_user(request: Request, number: str) -> Order:
    order = Order.objects.filter(public_number=number, user=request.user).first()
    if order is None:
        raise NotFound("Order was not found")
    return order


def seller_order_for_user(request: Request, identifier: Any) -> SellerOrder:
    memberships = SellerMember.objects.filter(user=request.user, active=True).values("seller_id")
    order = SellerOrder.objects.filter(pk=identifier, seller_id__in=memberships).first()
    if order is None:
        raise NotFound("Seller order was not found")
    return order


def shipment_payload(item: Shipment) -> dict[str, Any]:
    return {
        "id": str(item.id),
        "package_number": item.package.public_number,
        "seller_order_number": item.package.seller_order.public_number,
        "carrier": {"code": item.carrier.code, "name": item.carrier.name},
        "tracking_code": item.tracking_code,
        "status": item.status,
        "latest_occurred_at": item.latest_occurred_at,
        "delivered_at": item.delivered_at,
        "events": list(
            item.events.order_by("occurred_at").values("status", "occurred_at", "applied")
        ),
    }


def return_payload(item: ReturnCase, *, internal: bool = False) -> dict[str, Any]:
    payload = {
        "id": str(item.id),
        "public_number": item.public_number,
        "order_number": item.order.public_number,
        "status": item.status,
        "reason_code": item.reason_code,
        "requested_resolution": item.requested_resolution,
        "eligibility": item.eligibility,
        "due_at": item.due_at,
        "items": [
            {
                "id": str(line.id),
                "order_line_id": str(line.order_line_id),
                "quantity": line.quantity,
                "outcome": line.outcome,
                "approved_refund_minor": line.approved_refund_minor,
            }
            for line in item.items.all()
        ],
        "timeline": list(
            item.events.filter(visibility="public").values(
                "from_state", "to_state", "reason", "occurred_at"
            )
        ),
    }
    if internal:
        payload["description"] = decrypt_text(item.description_encrypted)
    return payload


def sourcing_payload(item: SourcingRequest, *, owner: bool = False) -> dict[str, Any]:
    return {
        "id": str(item.id),
        "public_number": item.public_number,
        "request_type": item.request_type,
        "name": item.name,
        "brand_name": item.brand_name,
        "market": item.market,
        "visibility": item.visibility,
        "status": item.status,
        "vote_count": item.vote_count,
        "duplicate_of": item.duplicate_of.public_number if item.duplicate_of else None,
        "linked_sku_id": str(item.linked_sku_id) if item.linked_sku_id else None,
        "transitions": list(
            item.transitions.values("from_state", "to_state", "public_note", "occurred_at")
        ),
        **({"details": item.details} if owner else {}),
    }


def ticket_payload(item: SupportTicket, *, internal: bool = False) -> dict[str, Any]:
    return {
        "id": str(item.id),
        "public_number": item.public_number,
        "category": item.category,
        "severity": item.severity,
        "subject": item.subject,
        "status": item.status,
        "channel": item.channel,
        "first_response_due_at": item.first_response_due_at,
        "resolution_due_at": item.resolution_due_at,
        "messages": [
            {
                "id": str(message.id),
                "kind": message.kind,
                "channel": message.channel,
                "body": message.body_redacted,
                "created_at": message.created_at,
            }
            for message in item.messages.all()
            if internal or message.kind == "public"
        ],
    }


class OrderFulfillmentView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(
        operation_id="operations_order_fulfillment_retrieve",
        responses=GenericOutputSerializer,
    )
    def get(self, request: Request, public_number: str) -> Response:
        order = order_for_user(request, public_number)
        shipments = Shipment.objects.filter(package__seller_order__order=order).select_related(
            "package__seller_order", "carrier"
        )
        return Response({"results": [shipment_payload(item) for item in shipments]})


class SellerPackageView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=PackageInputSerializer, responses={201: GenericOutputSerializer})
    def post(self, request: Request, seller_order_id: Any) -> Response:
        serializer = PackageInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        package = call(
            create_fulfillment_package,
            seller_order=seller_order_for_user(request, seller_order_id),
            actor=request.user,
            **serializer.validated_data,
        )
        return Response(
            {
                "id": str(package.id),
                "public_number": package.public_number,
                "status": package.status,
            },
            status=status.HTTP_201_CREATED,
        )


class SellerShipmentView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=ShipmentInputSerializer, responses={201: GenericOutputSerializer})
    def post(self, request: Request, package_id: Any) -> Response:
        serializer = ShipmentInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        package = FulfillmentPackage.objects.filter(
            pk=package_id,
            seller_order__seller__members__user=request.user,
            seller_order__seller__members__active=True,
        ).first()
        if package is None:
            raise NotFound("Package was not found")
        carrier = Carrier.objects.filter(
            code=serializer.validated_data["carrier_code"], status="active"
        ).first()
        if carrier is None:
            raise NotFound("Carrier was not found")
        shipment = call(
            create_shipment,
            package=package,
            carrier=carrier,
            tracking_code=serializer.validated_data["tracking_code"],
            actor=request.user,
        )
        return Response(shipment_payload(shipment), status=status.HTTP_201_CREATED)


class CarrierEventView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)
    authentication_classes: tuple[Any, ...] = ()
    throttle_classes = (ScopedRateThrottle,)
    throttle_scope = "carrier_webhook"

    @extend_schema(
        parameters=[CARRIER_SIGNATURE_PARAMETER],
        request=CarrierEventInputSerializer,
        responses=GenericOutputSerializer,
    )
    def post(self, request: Request, carrier_code: str) -> Response:
        serializer = CarrierEventInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        carrier = Carrier.objects.filter(code=carrier_code, status="active").first()
        if carrier is None:
            raise NotFound("Carrier was not found")
        secret = call(carrier_webhook_secret, carrier=carrier)
        if not hmac.compare_digest(
            request.headers.get("X-Carrier-Signature", ""),
            carrier_signature(serializer.validated_data, secret=secret),
        ):
            raise PermissionDenied("Carrier signature is invalid")
        shipment = (
            Shipment.objects.select_related("carrier", "package__seller_order")
            .filter(
                carrier=carrier,
                tracking_code=serializer.validated_data["tracking_code"],
            )
            .first()
        )
        if shipment is None:
            raise NotFound("Shipment was not found")
        event, duplicate = call(
            apply_carrier_event,
            shipment=shipment,
            external_event_id=serializer.validated_data["event_id"],
            status=serializer.validated_data["status"],
            occurred_at=serializer.validated_data["occurred_at"],
            payload=serializer.validated_data,
        )
        return Response(
            {"event_id": str(event.id), "applied": event.applied, "duplicate": duplicate}
        )


class ReturnListCreateView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)
    throttle_classes = (ScopedRateThrottle,)
    throttle_scope = "operations_mutation"

    @extend_schema(operation_id="operations_returns_list", responses=GenericOutputSerializer)
    def get(self, request: Request) -> Response:
        cases = (
            ReturnCase.objects.filter(user=request.user)
            .select_related("order")
            .prefetch_related("items", "events")
        )
        return Response({"results": [return_payload(item) for item in cases]})

    @extend_schema(
        operation_id="operations_returns_create",
        request=ReturnInputSerializer,
        responses={201: GenericOutputSerializer},
    )
    def post(self, request: Request) -> Response:
        serializer = ReturnInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        order = order_for_user(request, data.pop("order_public_number"))
        case = call(create_return_case, order=order, user=request.user, **data)
        return Response(return_payload(case), status=status.HTTP_201_CREATED)


class ReturnDetailView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(operation_id="operations_returns_retrieve", responses=GenericOutputSerializer)
    def get(self, request: Request, public_number: str) -> Response:
        case = ReturnCase.objects.filter(public_number=public_number, user=request.user).first()
        if case is None:
            raise NotFound("Return was not found")
        return Response(return_payload(case))


class ReturnDisputeView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=ReturnDisputeInputSerializer, responses={201: GenericOutputSerializer})
    def post(self, request: Request, public_number: str) -> Response:
        serializer = ReturnDisputeInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        case = ReturnCase.objects.filter(public_number=public_number, user=request.user).first()
        if case is None:
            raise NotFound("Return was not found")
        item = call(
            open_return_dispute,
            return_case=case,
            user=request.user,
            **serializer.validated_data,
        )
        return Response(
            {
                "id": str(item.id),
                "public_number": item.public_number,
                "status": item.status,
                "due_at": item.due_at,
            },
            status=status.HTTP_201_CREATED,
        )


class ReturnDisputeResolutionView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("support:operate", "refund:approve_high")

    @extend_schema(request=ReturnDisputeResolutionSerializer, responses=GenericOutputSerializer)
    def post(self, request: Request, dispute_id: Any) -> Response:
        serializer = ReturnDisputeResolutionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        dispute = ReturnDispute.objects.filter(pk=dispute_id).first()
        if dispute is None:
            raise NotFound("Return dispute was not found")
        item = call(
            resolve_return_dispute,
            dispute=dispute,
            actor=request.user,
            **serializer.validated_data,
        )
        return Response({"id": str(item.id), "status": item.status})


class ReturnInspectView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("support:operate", "refund:approve_limited")

    @extend_schema(request=InspectionInputSerializer, responses=GenericOutputSerializer)
    def post(self, request: Request, return_id: Any) -> Response:
        serializer = InspectionInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        case = ReturnCase.objects.filter(pk=return_id).first()
        if case is None:
            raise NotFound("Return was not found")
        case = call(
            inspect_return,
            return_case=case,
            actor=request.user,
            **serializer.validated_data,
        )
        return Response(return_payload(case, internal=True))


class RefundView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("refund:approve_limited", "refund:approve_high")

    @extend_schema(
        operation_id="operations_refund_request",
        parameters=[IDEMPOTENCY_PARAMETER],
        request=None,
        responses={201: GenericOutputSerializer},
    )
    def post(self, request: Request, return_id: Any) -> Response:
        key = request.headers.get("Idempotency-Key", "")
        if not key:
            raise ValidationError({"idempotency_key": "Idempotency-Key is required"})
        case = ReturnCase.objects.filter(pk=return_id).first()
        if case is None:
            raise NotFound("Return was not found")
        refund = call(request_refund, return_case=case, actor=request.user, idempotency_key=key)
        return Response(
            {"id": str(refund.id), "reference": refund.public_reference, "status": refund.status},
            status=status.HTTP_201_CREATED,
        )


class RefundApproveView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("refund:approve_limited", "refund:approve_high")

    @extend_schema(request=ApprovalInputSerializer, responses=GenericOutputSerializer)
    def post(self, request: Request, refund_id: Any) -> Response:
        serializer = ApprovalInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        refund = Refund.objects.filter(pk=refund_id).first()
        if refund is None:
            raise NotFound("Refund was not found")
        refund = call(
            approve_refund,
            refund=refund,
            actor=request.user,
            **serializer.validated_data,
        )
        return Response({"id": str(refund.id), "status": refund.status})


class RefundCompleteView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("finance:reconcile", "refund:approve_high")

    @extend_schema(request=None, responses=GenericOutputSerializer)
    def post(self, request: Request, refund_id: Any) -> Response:
        refund = Refund.objects.filter(pk=refund_id).first()
        if refund is None:
            raise NotFound("Refund was not found")
        refund = call(complete_refund, refund=refund, actor=request.user)
        return Response(
            {
                "id": str(refund.id),
                "status": refund.status,
                "receipt_hash": refund.receipt_hash,
            }
        )


class SourcingSuggestionView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(
        operation_id="operations_sourcing_suggestions", responses=GenericOutputSerializer
    )
    def get(self, request: Request) -> Response:
        return Response(
            {
                "results": sourcing_suggestions(
                    name=request.query_params.get("name", ""),
                    brand_name=request.query_params.get("brand_name", ""),
                )
            }
        )


class SourcingListCreateView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)
    throttle_classes = (ScopedRateThrottle,)
    throttle_scope = "operations_mutation"

    @extend_schema(responses=GenericOutputSerializer)
    def get(self, request: Request) -> Response:
        items = SourcingRequest.objects.filter(requester=request.user).prefetch_related(
            "transitions"
        )
        return Response({"results": [sourcing_payload(item, owner=True) for item in items]})

    @extend_schema(request=SourcingInputSerializer, responses={201: GenericOutputSerializer})
    def post(self, request: Request) -> Response:
        serializer = SourcingInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = call(create_sourcing_request, user=request.user, payload=serializer.validated_data)
        return Response(sourcing_payload(item, owner=True), status=status.HTTP_201_CREATED)


class SourcingTransitionView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("sourcing:operate",)

    @extend_schema(request=SourcingTransitionInputSerializer, responses=GenericOutputSerializer)
    def post(self, request: Request, request_id: Any) -> Response:
        serializer = SourcingTransitionInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        linked_sku = SKU.objects.filter(pk=data.pop("linked_sku_id", None)).first()
        item = SourcingRequest.objects.filter(pk=request_id).first()
        if item is None:
            raise NotFound("Sourcing request was not found")
        item = call(
            transition_sourcing,
            request=item,
            actor=request.user,
            linked_sku=linked_sku,
            **data,
        )
        return Response(sourcing_payload(item, owner=True))


class TicketListCreateView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)
    throttle_classes = (ScopedRateThrottle,)
    throttle_scope = "operations_mutation"

    @extend_schema(operation_id="operations_tickets_list", responses=GenericOutputSerializer)
    def get(self, request: Request) -> Response:
        tickets = SupportTicket.objects.filter(user=request.user).prefetch_related("messages")
        return Response({"results": [ticket_payload(item) for item in tickets]})

    @extend_schema(
        operation_id="operations_tickets_create",
        request=TicketInputSerializer,
        responses={201: GenericOutputSerializer},
    )
    def post(self, request: Request) -> Response:
        serializer = TicketInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        number = data.pop("order_public_number", "")
        order = order_for_user(request, number) if number else None
        ticket = call(create_support_ticket, user=request.user, order=order, **data)
        return Response(ticket_payload(ticket), status=status.HTTP_201_CREATED)


class TicketDetailView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(operation_id="operations_tickets_retrieve", responses=GenericOutputSerializer)
    def get(self, request: Request, public_number: str) -> Response:
        ticket = SupportTicket.objects.filter(
            public_number=public_number, user=request.user
        ).first()
        if ticket is None:
            raise NotFound("Ticket was not found")
        return Response(ticket_payload(ticket))

    @extend_schema(
        operation_id="operations_ticket_message_create",
        request=TicketMessageInputSerializer,
        responses={201: GenericOutputSerializer},
    )
    def post(self, request: Request, public_number: str) -> Response:
        serializer = TicketMessageInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        ticket = SupportTicket.objects.filter(
            public_number=public_number, user=request.user
        ).first()
        if ticket is None:
            raise NotFound("Ticket was not found")
        data = serializer.validated_data
        if data["kind"] == "internal":
            raise PermissionDenied("Customer cannot add internal notes")
        message = call(add_support_message, ticket=ticket, actor=request.user, **data)
        return Response(
            {"id": str(message.id), "body": message.body_redacted},
            status=status.HTTP_201_CREATED,
        )


class ConsoleTicketTransitionView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("support:operate",)

    @extend_schema(request=TicketTransitionInputSerializer, responses=GenericOutputSerializer)
    def post(self, request: Request, ticket_id: Any) -> Response:
        serializer = TicketTransitionInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        ticket = SupportTicket.objects.filter(pk=ticket_id).first()
        if ticket is None:
            raise NotFound("Ticket was not found")
        item = call(
            transition_support_ticket,
            ticket=ticket,
            actor=request.user,
            **serializer.validated_data,
        )
        return Response(ticket_payload(item, internal=True))


class KnowledgeListView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(request=None, responses=GenericOutputSerializer)
    def get(self, request: Request) -> Response:
        articles = KnowledgeArticle.objects.filter(status="published", audience="customer")
        results: dict[str, dict[str, Any]] = {
            str(item["slug"]): dict(item)
            for item in articles.values("slug", "title", "locale", "version", "body", "citations")
        }
        now = timezone.now()
        chunks = KnowledgeChunk.objects.filter(status="active", access_level="public").filter(
            Q(valid_until__isnull=True) | Q(valid_until__gt=now)
        )
        for chunk in chunks:
            slug = chunk.citation_url.rstrip("/").rsplit("/", 1)[-1]
            results.setdefault(
                slug,
                {
                    "slug": slug,
                    "title": chunk.title,
                    "locale": chunk.locale,
                    "version": chunk.source_revision,
                    "body": chunk.content,
                    "citations": [],
                },
            )
        return Response({"results": sorted(results.values(), key=lambda item: item["title"])})


class AssistantView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)
    throttle_classes = (ScopedRateThrottle,)
    throttle_scope = "assistant"

    @extend_schema(
        parameters=[SESSION_PARAMETER],
        request=AssistantInputSerializer,
        responses=GenericOutputSerializer,
    )
    def post(self, request: Request) -> Response:
        serializer = AssistantInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        session = request.headers.get("X-Assistant-Session", "")
        if len(session) < 20:
            raise ValidationError({"session": "A strong assistant session token is required"})
        data = serializer.validated_data
        conversation_id = data.pop("conversation_id", None)
        conversation = AIConversation.objects.filter(pk=conversation_id).first()
        if conversation_id and conversation is None:
            raise NotFound("Conversation was not found")
        result = call(
            ask_assistant,
            session_token=session,
            user=request.user,
            conversation=conversation,
            **data,
        )
        return Response(result)


class AssistantLiveFactsView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(responses=GenericOutputSerializer)
    def get(self, request: Request, sku_id: Any) -> Response:
        sku = SKU.objects.filter(pk=sku_id, published_revision__isnull=False).first()
        if sku is None:
            raise NotFound("SKU was not found")
        return Response(live_sku_facts(sku=sku))


class AssistantConversationDetailView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=None, responses={204: None})
    def delete(self, request: Request, conversation_id: Any) -> Response:
        conversation = AIConversation.objects.filter(pk=conversation_id, user=request.user).first()
        if conversation is None:
            raise NotFound("Conversation was not found")
        call(delete_ai_conversation, conversation=conversation, user=request.user)
        return Response(status=status.HTTP_204_NO_CONTENT)


class AssistantToolView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(
        parameters=[IDEMPOTENCY_PARAMETER],
        request=ToolDraftInputSerializer,
        responses={201: GenericOutputSerializer},
    )
    def post(self, request: Request) -> Response:
        serializer = ToolDraftInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        idempotency_key = request.headers.get("Idempotency-Key", "")
        if not idempotency_key:
            raise ValidationError({"idempotency_key": "Idempotency-Key is required"})
        data = serializer.validated_data
        conversation = AIConversation.objects.filter(
            pk=data.pop("conversation_id"), user=request.user
        ).first()
        if conversation is None:
            raise NotFound("Conversation was not found")
        tool = call(
            draft_ai_tool,
            conversation=conversation,
            idempotency_key=idempotency_key,
            **data,
        )
        return Response(
            {
                "id": str(tool.id),
                "status": tool.status,
                "requires_confirmation": True,
            },
            status=status.HTTP_201_CREATED,
        )


class AssistantToolConfirmView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=None, responses=GenericOutputSerializer)
    def post(self, request: Request, tool_id: Any) -> Response:
        tool = AIToolCall.objects.filter(pk=tool_id).first()
        if tool is None:
            raise NotFound("Tool draft was not found")
        tool = call(confirm_ai_tool, tool=tool, user=request.user)
        return Response({"id": str(tool.id), "status": tool.status, "result": tool.result_redacted})


class ConsultationListCreateView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)
    throttle_classes = (ScopedRateThrottle,)
    throttle_scope = "operations_mutation"

    @extend_schema(operation_id="operations_consultations_list", responses=GenericOutputSerializer)
    def get(self, request: Request) -> Response:
        items = Consultation.objects.filter(user=request.user).select_related("expert__user")
        return Response(
            {
                "results": [
                    {
                        "public_number": item.public_number,
                        "status": item.status,
                        "channel": item.channel,
                        "starts_at": item.starts_at,
                        "ends_at": item.ends_at,
                        "expert": item.expert.user.email,
                    }
                    for item in items
                ]
            }
        )

    @extend_schema(
        operation_id="operations_consultations_create",
        request=ConsultationInputSerializer,
        responses={201: GenericOutputSerializer},
    )
    def post(self, request: Request) -> Response:
        serializer = ConsultationInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = call(schedule_consultation, user=request.user, **serializer.validated_data)
        return Response(
            {
                "id": str(item.id),
                "public_number": item.public_number,
                "status": item.status,
                "starts_at": item.starts_at,
            },
            status=status.HTTP_201_CREATED,
        )


class ConsultationDetailView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(
        operation_id="operations_consultations_change",
        request=ConsultationChangeInputSerializer,
        responses=GenericOutputSerializer,
    )
    def post(self, request: Request, public_number: str) -> Response:
        serializer = ConsultationChangeInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = Consultation.objects.filter(public_number=public_number, user=request.user).first()
        if item is None:
            raise NotFound("Consultation was not found")
        data = serializer.validated_data
        if data["action"] == "reschedule":
            item = call(
                reschedule_consultation,
                consultation=item,
                user=request.user,
                starts_at=data["starts_at"],
            )
        else:
            item = call(
                cancel_consultation,
                consultation=item,
                user=request.user,
                reason=data["reason"],
            )
        return Response(
            {
                "public_number": item.public_number,
                "status": item.status,
                "starts_at": item.starts_at,
                "cancelled_at": item.cancelled_at,
            }
        )


class AnalyticsEventView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)
    throttle_classes = (ScopedRateThrottle,)
    throttle_scope = "analytics"

    @extend_schema(
        parameters=[IDEMPOTENCY_PARAMETER],
        request=AnalyticsInputSerializer,
        responses={202: GenericOutputSerializer},
    )
    def post(self, request: Request) -> Response:
        serializer = AnalyticsInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        idempotency_key = request.headers.get("Idempotency-Key", "")
        if not idempotency_key:
            raise ValidationError({"idempotency_key": "Idempotency-Key is required"})
        event = call(
            record_analytics_event,
            user=request.user,
            session_token=request.headers.get("X-Analytics-Session", ""),
            idempotency_key=idempotency_key,
            **serializer.validated_data,
        )
        return Response(
            {"id": str(event.id), "status": "accepted"},
            status=status.HTTP_202_ACCEPTED,
        )


class LoyaltyView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(responses=GenericOutputSerializer)
    def get(self, request: Request) -> Response:
        account, _ = LoyaltyAccount.objects.get_or_create(user=request.user)
        return Response(
            {
                "tier": account.tier,
                "available_points": account.available_points,
                "pending_points": account.pending_points,
                "entries": list(
                    account.entries.values(
                        "event_type",
                        "points",
                        "balance_after",
                        "reference_type",
                        "reference_id",
                        "expires_at",
                        "created_at",
                    )[:100]
                ),
            }
        )


class WalletView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(responses=GenericOutputSerializer)
    def get(self, request: Request) -> Response:
        accounts = WalletAccount.objects.filter(user=request.user).prefetch_related("entries")
        return Response(
            {
                "results": [
                    {
                        "currency": account.currency,
                        "available_minor": account.available_minor,
                        "pending_minor": account.pending_minor,
                        "status": account.status,
                        "entries": list(
                            account.entries.values(
                                "event_type",
                                "amount_minor",
                                "available_after_minor",
                                "reference_type",
                                "reference_id",
                                "created_at",
                            )[:100]
                        ),
                    }
                    for account in accounts
                ]
            }
        )


class MarketingPreferenceView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(responses=GenericOutputSerializer)
    def get(self, request: Request) -> Response:
        return Response(
            {
                "results": list(
                    MarketingPreference.objects.filter(user=request.user).values(
                        "topic",
                        "channel",
                        "enabled",
                        "frequency_cap_per_week",
                        "quiet_hours",
                        "unsubscribed_at",
                    )
                )
            }
        )

    @extend_schema(
        request=MarketingPreferenceInputSerializer,
        responses=GenericOutputSerializer,
    )
    def post(self, request: Request) -> Response:
        serializer = MarketingPreferenceInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = call(set_marketing_preference, user=request.user, **serializer.validated_data)
        return Response(
            {
                "id": str(item.id),
                "topic": item.topic,
                "channel": item.channel,
                "enabled": item.enabled,
            }
        )


class RiskAppealView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=RiskAppealInputSerializer, responses={201: GenericOutputSerializer})
    def post(self, request: Request, public_number: str) -> Response:
        serializer = RiskAppealInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        case = RiskCase.objects.filter(public_number=public_number).first()
        if case is None:
            raise NotFound("Risk case was not found")
        item = call(
            submit_risk_appeal,
            case=case,
            user=request.user,
            **serializer.validated_data,
        )
        return Response({"id": str(item.id), "status": item.status}, status=status.HTTP_201_CREATED)


class GovernedExportView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("analytics:read", "audit:read")

    @extend_schema(request=GovernedExportInputSerializer, responses={201: GenericOutputSerializer})
    def post(self, request: Request) -> Response:
        serializer = GovernedExportInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = call(request_governed_export, actor=request.user, **serializer.validated_data)
        return Response(
            {"id": str(item.id), "public_number": item.public_number, "status": item.status},
            status=status.HTTP_201_CREATED,
        )


class GovernedExportApprovalView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("analytics:read", "audit:read")

    @extend_schema(request=None, responses=GenericOutputSerializer)
    def post(self, request: Request, export_id: Any) -> Response:
        item = GovernedExport.objects.filter(pk=export_id).first()
        if item is None:
            raise NotFound("Export request was not found")
        item = call(approve_governed_export, item=item, actor=request.user)
        return Response({"id": str(item.id), "status": item.status})


class ImpersonationView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("system:manage",)

    @extend_schema(request=ImpersonationInputSerializer, responses={201: GenericOutputSerializer})
    def post(self, request: Request) -> Response:
        serializer = ImpersonationInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        subject = User.objects.filter(pk=data.pop("subject_id")).first()
        if subject is None:
            raise NotFound("User was not found")
        item = call(start_impersonation, actor=request.user, subject=subject, **data)
        return Response(
            {
                "id": str(item.id),
                "expires_at": item.expires_at,
                "financial_actions_blocked": item.financial_actions_blocked,
            },
            status=status.HTTP_201_CREATED,
        )


class OperationsDashboardView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("analytics:read", "audit:read", "system:manage")

    @extend_schema(responses=GenericOutputSerializer)
    def get(self, request: Request) -> Response:
        return Response(operations_dashboard())


class FeatureFlagView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("system:manage", "ai:manage")

    @extend_schema(request=FeatureFlagInputSerializer, responses=GenericOutputSerializer)
    def post(self, request: Request, key: str) -> Response:
        serializer = FeatureFlagInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        flag = FeatureFlag.objects.filter(key=key).first()
        if flag is None:
            raise NotFound("Feature flag was not found")
        flag = call(change_feature_flag, flag=flag, actor=request.user, **serializer.validated_data)
        return Response(
            {
                "key": flag.key,
                "enabled": flag.enabled,
                "kill_switch": flag.kill_switch,
                "version": flag.version,
            }
        )


class FeatureFlagRollbackView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("system:manage", "ai:manage")

    @extend_schema(
        request=FeatureFlagRollbackInputSerializer,
        responses=GenericOutputSerializer,
    )
    def post(self, request: Request, key: str) -> Response:
        serializer = FeatureFlagRollbackInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        flag = FeatureFlag.objects.filter(key=key).first()
        revision = ConfigurationRevision.objects.filter(
            pk=serializer.validated_data["revision_id"], flag=flag
        ).first()
        if flag is None or revision is None:
            raise NotFound("Feature flag revision was not found")
        flag = call(
            rollback_feature_flag,
            flag=flag,
            revision=revision,
            actor=request.user,
            reason=serializer.validated_data["reason"],
        )
        return Response({"key": flag.key, "version": flag.version, "enabled": flag.enabled})


class ConsoleOperationsQueueView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = (
        "support:operate",
        "sourcing:operate",
        "finance:read",
        "analytics:read",
        "ai:manage",
        "system:manage",
    )

    @extend_schema(responses=GenericOutputSerializer)
    def get(self, request: Request, domain: str) -> Response:
        domain_permissions = {
            "returns": ("support:operate", "refund:approve_limited", "refund:approve_high"),
            "sourcing": ("sourcing:operate",),
            "support": ("support:operate",),
            "finance": ("finance:read",),
            "assistant": ("ai:manage",),
            "release": ("system:manage", "audit:read"),
        }
        permissions = domain_permissions.get(domain)
        if permissions is None:
            raise NotFound("Operations domain was not found")
        if not request.user.is_superuser and not any(
            evaluate_access(
                user=request.user,
                resource=permission.split(":", 1)[0],
                action=permission.split(":", 1)[1],
            ).allowed
            for permission in permissions
        ):
            raise PermissionDenied("This operations domain requires a dedicated role.")
        if domain == "returns":
            return_items = ReturnCase.objects.select_related("order").prefetch_related(
                "items", "events"
            )
            return Response({"results": [return_payload(item) for item in return_items[:100]]})
        if domain == "sourcing":
            sourcing_items = SourcingRequest.objects.prefetch_related("transitions")
            return Response(
                {"results": [sourcing_payload(item, owner=True) for item in sourcing_items[:100]]}
            )
        if domain == "support":
            support_items = SupportTicket.objects.prefetch_related("messages")
            return Response(
                {"results": [ticket_payload(item, internal=True) for item in support_items[:100]]}
            )
        if domain == "finance":
            return Response(
                {
                    "journals": list(
                        FinancialJournal.objects.values(
                            "id",
                            "reference_type",
                            "reference_id",
                            "event_type",
                            "currency",
                            "posted_at",
                        )[:100]
                    ),
                    "payment_disputes": list(
                        PaymentDispute.objects.values(
                            "id",
                            "public_number",
                            "provider_reference",
                            "amount_minor",
                            "currency",
                            "reason_code",
                            "response_due_at",
                            "status",
                        )[:100]
                    ),
                    "invariants": operations_dashboard()["finance"],
                }
            )
        if domain == "assistant":
            policy = AIPolicy.objects.filter(active=True).first()
            latest = AIEvaluationRun.objects.order_by("-created_at").first()
            return Response(
                {
                    "policy": policy.version if policy else None,
                    "latest_evaluation": latest.metrics if latest else None,
                    "dashboard": operations_dashboard()["ai"],
                }
            )
        if domain == "release":
            readiness = ReleaseReadiness.objects.first()
            return Response(
                {
                    "requirements": RequirementEvidence.objects.count(),
                    "status": readiness.status if readiness else "missing",
                    "blockers": readiness.blockers if readiness else [],
                }
            )
        raise NotFound("Operations domain was not found")


class ConsoleAIEvaluationView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("ai:manage",)

    @extend_schema(request=None, responses=GenericOutputSerializer)
    def post(self, request: Request) -> Response:
        policy = AIPolicy.objects.filter(active=True, status="active").first()
        if policy is None:
            raise NotFound("Active AI policy was not found")
        run = call(run_ai_evaluation, policy=policy)
        return Response({"id": str(run.id), "status": run.status, "metrics": run.metrics})


class SettlementCreateView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("finance:reconcile",)

    @extend_schema(request=SettlementInputSerializer, responses={201: GenericOutputSerializer})
    def post(self, request: Request) -> Response:
        serializer = SettlementInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        statement = SellerStatement.objects.filter(
            pk=serializer.validated_data["statement_id"]
        ).first()
        if statement is None:
            raise NotFound("Statement was not found")
        item = call(create_settlement, statement=statement, actor=request.user)
        return Response({"id": str(item.id), "status": item.status}, status=status.HTTP_201_CREATED)


class SettlementApprovalView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("finance:reconcile",)

    @extend_schema(request=ApprovalInputSerializer, responses=GenericOutputSerializer)
    def post(self, request: Request, settlement_id: Any) -> Response:
        serializer = ApprovalInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = Settlement.objects.filter(pk=settlement_id).first()
        if item is None:
            raise NotFound("Settlement was not found")
        item = call(
            approve_settlement,
            settlement=item,
            actor=request.user,
            **serializer.validated_data,
        )
        return Response({"id": str(item.id), "status": item.status})


class SettlementPayView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("finance:reconcile",)

    @extend_schema(request=None, responses=GenericOutputSerializer)
    def post(self, request: Request, settlement_id: Any) -> Response:
        item = Settlement.objects.filter(pk=settlement_id).first()
        if item is None:
            raise NotFound("Settlement was not found")
        item = call(pay_settlement, settlement=item, actor=request.user)
        return Response(
            {
                "id": str(item.id),
                "status": item.status,
                "bank_reference": item.bank_reference,
            }
        )


class RecommendationEventView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(request=BehaviorEventInputSerializer, responses={201: GenericOutputSerializer})
    def post(self, request: Request) -> Response:
        serializer = BehaviorEventInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        event = call_extension(record_behavior, user=request.user, **serializer.validated_data)
        return Response({"id": str(event.id), "accepted": True}, status=status.HTTP_201_CREATED)


class RecommendationFeedView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(responses=GenericOutputSerializer)
    def get(self, request: Request) -> Response:
        requested = request.query_params.get("personalized", "false").lower() == "true"
        profile_enabled = bool(
            getattr(
                getattr(request.user, "customer_profile", None),
                "personalization_enabled",
                False,
            )
        )
        try:
            limit = min(max(int(request.query_params.get("limit", "20")), 1), 50)
        except ValueError as error:
            raise ValidationError({"limit": "Limit must be an integer"}) from error
        return Response(
            recommendation_feed(
                user=request.user,
                session_token=request.query_params.get("session_token", ""),
                personalization_enabled=requested and profile_enabled,
                limit=limit,
            )
        )


class SubscriptionView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(responses=GenericOutputSerializer)
    def get(self, request: Request) -> Response:
        plans = SubscriptionPlan.objects.filter(enabled=True).order_by("price_minor")
        subscriptions = Subscription.objects.filter(user=request.user).select_related("plan")
        return Response(
            {
                "plans": list(
                    plans.values(
                        "id", "code", "name", "description", "billing_period_days",
                        "price_minor", "currency", "benefits", "version",
                    )
                ),
                "subscriptions": [
                    {
                        "id": str(item.id),
                        "plan": item.plan.code,
                        "status": item.status,
                        "starts_at": item.starts_at,
                        "ends_at": item.ends_at,
                        "cancel_at_period_end": item.cancel_at_period_end,
                    }
                    for item in subscriptions
                ],
            }
        )

    @extend_schema(request=SubscriptionInputSerializer, responses={201: GenericOutputSerializer})
    def post(self, request: Request) -> Response:
        serializer = SubscriptionInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = call_extension(subscribe, user=request.user, **serializer.validated_data)
        return Response(
            {"id": str(item.id), "status": item.status, "payment_required": True},
            status=status.HTTP_201_CREATED,
        )


class LoyaltyProfileView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(responses=GenericOutputSerializer)
    def get(self, request: Request) -> Response:
        account = LoyaltyAccount.objects.filter(user=request.user).first()
        membership = getattr(request.user, "tier_membership", None)
        return Response(
            {
                "points": account.points if account else 0,
                "tier": (
                    {
                        "code": membership.tier.code,
                        "name": membership.tier.name,
                        "benefits": membership.tier.benefits,
                        "expires_at": membership.expires_at,
                    }
                    if membership else None
                ),
            }
        )


class ConsoleAIProviderView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("ai:manage", "system:manage")

    @extend_schema(responses=GenericOutputSerializer)
    def get(self, request: Request) -> Response:
        return Response({"results": provider_health_projection()})

    @extend_schema(request=AIProviderInputSerializer, responses=GenericOutputSerializer)
    def post(self, request: Request) -> Response:
        serializer = AIProviderInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = dict(serializer.validated_data)
        code = data.pop("code")
        if data["enabled"] and not data.get("credential_reference"):
            raise ValidationError(
                {"credential_reference": "Enabled providers require a secret reference"}
            )
        profile, created = AIProviderProfile.objects.update_or_create(code=code, defaults=data)
        return Response(
            {"id": str(profile.id), "code": profile.code, "enabled": profile.enabled},
            status=status.HTTP_201_CREATED if created else status.HTTP_200_OK,
        )


class ConsoleAIResearchView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("ai:manage", "catalog:publish")

    @extend_schema(responses=GenericOutputSerializer)
    def get(self, request: Request) -> Response:
        jobs = AIResearchJob.objects.select_related("product").order_by("-created_at")[:200]
        return Response(
            {"results": [
                {
                    "id": str(item.id), "public_number": item.public_number,
                    "product": item.product.canonical_name if item.product else None,
                    "question": item.question, "allowed_domains": item.allowed_domains,
                    "status": item.status, "confidence": item.confidence,
                }
                for item in jobs
            ]}
        )

    @extend_schema(request=AIResearchInputSerializer, responses={201: GenericOutputSerializer})
    def post(self, request: Request) -> Response:
        serializer = AIResearchInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        job = call_extension(
            create_research_job, requested_by=request.user, **serializer.validated_data
        )
        return Response(
            {"id": str(job.id), "public_number": job.public_number, "status": job.status},
            status=status.HTTP_201_CREATED,
        )


class ConsoleNarrationView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("ai:manage", "catalog:publish", "support:operate")

    @extend_schema(
        request=NarrationRequestInputSerializer,
        responses={201: GenericOutputSerializer},
    )
    def post(self, request: Request) -> Response:
        serializer = NarrationRequestInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = call_extension(
            create_narration_request, requested_by=request.user, **serializer.validated_data
        )
        return Response(
            {"id": str(item.id), "public_number": item.public_number, "status": item.status},
            status=status.HTTP_201_CREATED,
        )


class ConsoleNarrationScriptView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("ai:manage", "catalog:publish")

    @extend_schema(request=NarrationScriptInputSerializer, responses={201: GenericOutputSerializer})
    def post(self, request: Request, narration_id: Any) -> Response:
        serializer = NarrationScriptInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        narration = ProductNarrationRequest.objects.filter(pk=narration_id).first()
        if narration is None:
            raise NotFound("Narration request was not found")
        data = dict(serializer.validated_data)
        approve = data.pop("approve")
        script = NarrationScriptRevision.objects.create(
            request=narration,
            version=narration.scripts.count() + 1,
            **data,
            approved_by=request.user if approve else None,
            approved_at=timezone.now() if approve else None,
        )
        narration.status = (
            ProductNarrationRequest.Status.AUDIO_REVIEW
            if approve else ProductNarrationRequest.Status.SCRIPT_REVIEW
        )
        narration.save(update_fields=("status", "updated_at"))
        return Response(
            {"id": str(script.id), "version": script.version, "approved": approve},
            status=status.HTTP_201_CREATED,
        )


class ConsoleProductAudioView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("ai:manage", "catalog:publish")

    @extend_schema(
        request=ProductAudioPublishInputSerializer, responses={201: GenericOutputSerializer}
    )
    def post(self, request: Request, narration_id: Any) -> Response:
        serializer = ProductAudioPublishInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        narration = ProductNarrationRequest.objects.filter(pk=narration_id).first()
        if narration is None:
            raise NotFound("Narration request was not found")
        data = dict(serializer.validated_data)
        publish = data.pop("publish")
        script = NarrationScriptRevision.objects.filter(
            pk=data.pop("script_id"), request=narration, approved_at__isnull=False
        ).first()
        if script is None:
            raise ValidationError("An approved script is required")
        required_checks = {"duration_ok", "silence_ok", "loudness_ok", "transcript_match"}
        if publish and not all(data["quality_report"].get(key) for key in required_checks):
            raise ValidationError({"quality_report": "All publication checks must pass"})
        asset = ProductAudioAsset.objects.create(
            request=narration, script=script, **data, published=publish,
            published_by=request.user if publish else None,
            published_at=timezone.now() if publish else None,
        )
        if publish:
            ProductAudioAsset.objects.filter(request=narration, published=True).exclude(
                pk=asset.pk
            ).update(published=False)
            narration.status = ProductNarrationRequest.Status.PUBLISHED
            narration.save(update_fields=("status", "updated_at"))
        return Response(
            {"id": str(asset.id), "published": asset.published},
            status=status.HTTP_201_CREATED,
        )


class ProductAudioView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(responses=GenericOutputSerializer)
    def get(self, request: Request, slug: str) -> Response:
        asset = (
            ProductAudioAsset.objects.filter(
                request__product__slug=slug,
                request__product__published_revision_id=F("request__product_revision_id"),
                published=True,
            )
            .select_related("script", "request")
            .order_by("-published_at")
            .first()
        )
        if asset is None:
            raise NotFound("Published product audio was not found")
        return Response(
            {
                "url": asset.storage_reference, "mime_type": asset.mime_type,
                "duration_ms": asset.duration_ms, "locale": asset.request.locale,
                "transcript": asset.script.transcript, "ai_generated": True,
                "citations": asset.script.citations,
            }
        )


class AssistantMessageView(AssistantView):  # type: ignore[misc]
    serializer_class = AssistantInputSerializer

    @extend_schema(
        parameters=[SESSION_PARAMETER],
        request=AssistantInputSerializer,
        responses=GenericOutputSerializer,
    )
    def post(self, request: Request, conversation_id: Any) -> Response:
        mutable = request.data.copy()
        mutable["conversation_id"] = str(conversation_id)
        request._full_data = mutable
        return super().post(request)


class AssistantStreamView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)
    serializer_class = GenericOutputSerializer

    @extend_schema(parameters=[SESSION_PARAMETER], responses=OpenApiTypes.STR)
    def get(self, request: Request, conversation_id: Any) -> StreamingHttpResponse:
        session = request.headers.get("X-Assistant-Session", "")
        conversation = AIConversation.objects.filter(pk=conversation_id).first()
        if conversation is None or conversation.session_hash != stable_hash(
            session, purpose="ai-session"
        ):
            raise NotFound("Conversation was not found")

        def events():  # type: ignore[no-untyped-def]
            for message in conversation.messages.order_by("created_at"):
                payload = {
                    "id": str(message.id), "role": message.role,
                    "content": message.content_redacted, "citations": message.citations,
                }
                yield f"event: message\ndata: {json.dumps(payload, ensure_ascii=False)}\n\n"
            yield "event: done\ndata: {}\n\n"

        response = StreamingHttpResponse(events(), content_type="text/event-stream")
        response["Cache-Control"] = "no-cache"
        response["X-Accel-Buffering"] = "no"
        return response


class AssistantRealtimeSessionView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(request=RealtimeSessionInputSerializer, responses=GenericOutputSerializer)
    def post(self, request: Request) -> Response:
        serializer = RealtimeSessionInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        realtime_alias = (
            AIModelAlias.objects.filter(workload="realtime", enabled=True, provider__enabled=True)
            .select_related("provider")
            .order_by("provider__priority")
            .first()
        )
        if realtime_alias is None:
            return Response(
                {
                    "mode": "asr_llm_tts_fallback", "realtime_available": False,
                    "reason": "No healthy realtime provider is enabled",
                },
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )
        return Response(
            {
                "mode": "webrtc", "realtime_available": True,
                "provider": realtime_alias.provider.code,
                "model_alias": realtime_alias.alias,
                "session_bootstrap_required": True,
            }
        )
