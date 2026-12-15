from __future__ import annotations

from collections.abc import Callable
from datetime import timedelta
from typing import Any

from django.conf import settings
from django.db import transaction
from django.db.models import Count, Q
from django.utils import timezone
from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.exceptions import NotFound, PermissionDenied, ValidationError
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from catalog.models import SKU
from core.crypto import stable_hash
from iam.models import Role, RoleAssignment, User
from iam.policies import evaluate_access
from marketplace.models import (
    AuthenticityEvidence,
    CatalogOfferGap,
    InventoryJournal,
    Offer,
    OfferPrice,
    Seller,
    SellerAppeal,
    SellerApplication,
    SellerDocument,
    SellerFeed,
    SellerMember,
    StockItem,
    Warehouse,
)
from marketplace.services import (
    MarketplaceError,
    activate_offer,
    adjust_inventory,
    attach_application_document,
    audit_marketplace,
    create_application,
    create_offer,
    dashboard_payload,
    ensure_stock,
    grant_capability,
    ingest_feed_rows,
    public_offers_for_product,
    revalidate_seller,
    review_application,
    review_document,
    review_price,
    schedule_price,
    submit_application,
    suspend_seller,
    valid_capability,
)
from uploads.models import QuarantinedUpload

from .serializers import (
    AppealDecisionSerializer,
    AppealInputSerializer,
    ApplicationCreateSerializer,
    ApplicationDecisionSerializer,
    ApplicationDocumentInputSerializer,
    ApplicationSubmitSerializer,
    AuthenticityEvidenceSerializer,
    CapabilityInputSerializer,
    CatalogChangeRequestSerializer,
    CatalogOfferGapSerializer,
    FeedRunInputSerializer,
    GapDecisionSerializer,
    InventoryAdjustmentSerializer,
    InventoryJournalSerializer,
    MarketplaceEvidenceInputSerializer,
    MemberInviteSerializer,
    OfferInputSerializer,
    OfferPriceInputSerializer,
    OfferPriceSerializer,
    OfferSerializer,
    RevalidationSerializer,
    ReviewSerializer,
    SellerAppealInputSerializer,
    SellerApplicationSerializer,
    SellerCapabilitySerializer,
    SellerDocumentSerializer,
    SellerFeedRunSerializer,
    SellerFeedSerializer,
    SellerMemberSerializer,
    SellerSerializer,
    StockEnsureSerializer,
    StockItemSerializer,
    SuspendSerializer,
    WarehouseSerializer,
)


def marketplace_call(command: Callable[..., Any], **kwargs: Any) -> Any:
    try:
        return command(**kwargs)
    except MarketplaceError as error:
        raise ValidationError(str(error)) from error


def require_access(
    request: Request,
    resource: str,
    action: str,
    *,
    attributes: dict[str, Any] | None = None,
    require_mfa: bool = True,
) -> None:
    if require_mfa and not getattr(request.auth, "mfa_verified_at", None):
        raise PermissionDenied("A recently MFA-verified session is required")
    if request.user.is_superuser:
        return
    if not evaluate_access(
        user=request.user,
        resource=resource,
        action=action,
        attributes=attributes,
    ).allowed:
        raise PermissionDenied("This operation is outside the assigned role and scope")


def current_seller(request: Request, resource: str, action: str) -> Seller:
    memberships = SellerMember.objects.filter(user=request.user, active=True).select_related(
        "seller"
    )
    requested = request.headers.get("X-Seller-ID", "").strip()
    if requested:
        memberships = memberships.filter(seller_id=requested)
    membership = memberships.order_by("created_at").first()
    if membership is None:
        raise NotFound("Seller workspace was not found")
    seller = membership.seller
    require_access(request, resource, action, attributes={"seller": str(seller.id)})
    return seller


def seller_object(request: Request, seller_id: Any, resource: str, action: str) -> Seller:
    membership = (
        SellerMember.objects.filter(user=request.user, seller_id=seller_id, active=True)
        .select_related("seller")
        .first()
    )
    if membership is None:
        raise NotFound("Seller-scoped object was not found")
    require_access(
        request,
        resource,
        action,
        attributes={"seller": str(membership.seller_id)},
    )
    return membership.seller


class PublicProductOffersView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(responses=dict)
    def get(self, request: Request, slug: str) -> Response:
        if not SKU.objects.filter(
            product__slug=slug, product__published_revision__isnull=False
        ).exists():
            raise NotFound("Product not found")
        return Response(public_offers_for_product(slug))


class PublicSellerView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(responses=SellerSerializer)
    def get(self, request: Request, slug: str) -> Response:
        seller = Seller.objects.filter(slug=slug, status=Seller.Status.APPROVED).first()
        if seller is None:
            raise NotFound("Seller not found")
        payload = SellerSerializer(seller).data
        payload["active_offer_count"] = seller.offers.filter(status=Offer.Status.ACTIVE).count()
        payload["verification"] = "seller_verified"
        return Response(payload)


class SellerApplicationListCreateView(APIView):  # type: ignore[misc]
    @extend_schema(responses=SellerApplicationSerializer(many=True))
    def get(self, request: Request) -> Response:
        require_access(request, "seller", "apply", require_mfa=False)
        applications = SellerApplication.objects.filter(applicant=request.user).prefetch_related(
            "documents__upload"
        )
        return Response(SellerApplicationSerializer(applications, many=True).data)

    @extend_schema(request=ApplicationCreateSerializer, responses=SellerApplicationSerializer)
    def post(self, request: Request) -> Response:
        require_access(request, "seller", "apply", require_mfa=False)
        serializer = ApplicationCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        sensitive_payload = {
            "registration_number": data.pop("registration_number"),
            "tax_id": data.pop("tax_id", ""),
            "legal_name": data.pop("legal_name"),
            "beneficial_owners": data.pop("beneficial_owners", []),
        }
        requested_scopes = data.pop("requested_scopes", [])
        application = marketplace_call(
            create_application,
            applicant=request.user,
            sensitive_payload=sensitive_payload,
            requested_scopes=requested_scopes,
            **data,
        )
        applicant_role = Role.objects.filter(code="seller_applicant").first()
        if applicant_role:
            RoleAssignment.objects.get_or_create(
                user=request.user,
                role=applicant_role,
                scope_type="global",
                scope_id="*",
                defaults={"reason": "Seller application started"},
            )
        audit_marketplace(
            actor=request.user,
            action="seller.application.saved",
            resource=application,
            request=request,
        )
        return Response(
            SellerApplicationSerializer(application).data,
            status=status.HTTP_201_CREATED,
        )


class SellerApplicationDetailView(APIView):  # type: ignore[misc]
    def _get(self, request: Request, application_id: Any) -> SellerApplication:
        application = SellerApplication.objects.filter(
            pk=application_id, applicant=request.user
        ).first()
        if application is None:
            raise NotFound("Application not found")
        return application

    @extend_schema(responses=SellerApplicationSerializer)
    def get(self, request: Request, application_id: Any) -> Response:
        require_access(request, "seller", "apply", require_mfa=False)
        return Response(SellerApplicationSerializer(self._get(request, application_id)).data)


class ApplicationDocumentView(APIView):  # type: ignore[misc]
    @extend_schema(request=ApplicationDocumentInputSerializer, responses=SellerDocumentSerializer)
    def post(self, request: Request, application_id: Any) -> Response:
        require_access(request, "seller", "apply", require_mfa=False)
        application = SellerApplication.objects.filter(
            pk=application_id, applicant=request.user
        ).first()
        if application is None:
            raise NotFound("Application not found")
        serializer = ApplicationDocumentInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        upload = QuarantinedUpload.objects.filter(pk=data.pop("upload_id")).first()
        if upload is None:
            raise NotFound("Upload not found")
        document = marketplace_call(
            attach_application_document,
            application=application,
            actor=request.user,
            upload=upload,
            **data,
        )
        audit_marketplace(
            actor=request.user,
            action="seller.document.attached",
            resource=document,
            request=request,
        )
        return Response(SellerDocumentSerializer(document).data, status=status.HTTP_201_CREATED)


class ApplicationSubmitView(APIView):  # type: ignore[misc]
    @extend_schema(request=ApplicationSubmitSerializer, responses=SellerApplicationSerializer)
    def post(self, request: Request, application_id: Any) -> Response:
        require_access(request, "seller", "apply", require_mfa=False)
        serializer = ApplicationSubmitSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        application = SellerApplication.objects.filter(
            pk=application_id, applicant=request.user
        ).first()
        if application is None:
            raise NotFound("Application not found")
        application = marketplace_call(
            submit_application,
            application=application,
            actor=request.user,
            contract_version=settings.SELLER_CONTRACT_VERSION,
            contract_hash=settings.SELLER_CONTRACT_SHA256,
        )
        audit_marketplace(
            actor=request.user,
            action="seller.application.submitted",
            resource=application,
            request=request,
        )
        return Response(SellerApplicationSerializer(application).data)


class ApplicationAppealView(APIView):  # type: ignore[misc]
    @extend_schema(request=AppealInputSerializer, responses=dict)
    def post(self, request: Request, application_id: Any) -> Response:
        require_access(request, "seller", "apply", require_mfa=False)
        serializer = AppealInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        application = SellerApplication.objects.filter(
            pk=application_id,
            applicant=request.user,
            status__in=(SellerApplication.Status.REJECTED, SellerApplication.Status.SUSPENDED),
        ).first()
        if application is None:
            raise NotFound("Appealable application not found")
        appeal, created = SellerAppeal.objects.get_or_create(
            application=application,
            requester=request.user,
            status=SellerAppeal.Status.OPEN,
            defaults={"reason": serializer.validated_data["reason"]},
        )
        return Response(
            {"id": appeal.id, "status": appeal.status, "reason": appeal.reason},
            status=status.HTTP_201_CREATED if created else status.HTTP_200_OK,
        )


class SellerWorkspaceView(APIView):  # type: ignore[misc]
    @extend_schema(responses=dict)
    def get(self, request: Request) -> Response:
        memberships = SellerMember.objects.filter(user=request.user, active=True).select_related(
            "seller"
        )
        return Response(
            [
                {
                    "seller": SellerSerializer(item.seller).data,
                    "role": item.role,
                    "warehouse_scopes": item.warehouse_scopes,
                }
                for item in memberships
            ]
        )


class SellerAppealListCreateView(APIView):  # type: ignore[misc]
    @staticmethod
    def _require_mfa(request: Request) -> None:
        if not getattr(request.auth, "mfa_verified_at", None):
            raise PermissionDenied("A recently MFA-verified session is required")

    @extend_schema(responses=dict)
    def get(self, request: Request) -> Response:
        self._require_mfa(request)
        appeals = SellerAppeal.objects.filter(
            seller__members__user=request.user,
            seller__members__active=True,
        ).distinct()[:200]
        return Response(
            [
                {
                    "id": appeal.id,
                    "seller_id": appeal.seller_id,
                    "reason": appeal.reason,
                    "status": appeal.status,
                    "decision": appeal.decision,
                    "decided_at": appeal.decided_at,
                    "created_at": appeal.created_at,
                }
                for appeal in appeals
            ]
        )

    @extend_schema(request=SellerAppealInputSerializer, responses=dict)
    def post(self, request: Request) -> Response:
        self._require_mfa(request)
        serializer = SellerAppealInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        seller = Seller.objects.filter(
            pk=data["seller_id"],
            status__in=(Seller.Status.SUSPENDED, Seller.Status.REVALIDATION_DUE),
            members__user=request.user,
            members__active=True,
        ).first()
        if seller is None:
            raise NotFound("Appealable seller membership not found")
        appeal, created = SellerAppeal.objects.get_or_create(
            seller=seller,
            requester=request.user,
            status=SellerAppeal.Status.OPEN,
            defaults={"reason": data["reason"]},
        )
        return Response(
            {"id": appeal.id, "seller_id": seller.id, "status": appeal.status},
            status=status.HTTP_201_CREATED if created else status.HTTP_200_OK,
        )


class SellerDashboardView(APIView):  # type: ignore[misc]
    @extend_schema(responses=dict)
    def get(self, request: Request) -> Response:
        seller = current_seller(request, "seller", "manage")
        return Response(dashboard_payload(seller))


class SellerCatalogSearchView(APIView):  # type: ignore[misc]
    @extend_schema(responses=dict)
    def get(self, request: Request) -> Response:
        seller = current_seller(request, "offer", "manage")
        query = request.query_params.get("q", "").strip()[:200]
        skus = (
            SKU.objects.filter(
                published_revision__isnull=False,
                product__published_revision__isnull=False,
            )
            .select_related("product__brand", "product__category")
            .filter(Q(code__icontains=query) | Q(name__icontains=query))[:50]
        )
        return Response(
            [
                {
                    "id": item.id,
                    "code": item.code,
                    "name": item.name,
                    "product": item.product.canonical_name,
                    "brand": item.product.brand.canonical_name,
                    "coverage_level": item.product.coverage_level,
                    "capability": bool(valid_capability(seller, item)),
                }
                for item in skus
            ]
        )


class SellerCatalogChangeRequestView(APIView):  # type: ignore[misc]
    @extend_schema(responses=CatalogOfferGapSerializer(many=True))
    def get(self, request: Request) -> Response:
        seller = current_seller(request, "offer", "manage")
        gaps = seller.catalog_gaps.filter(feed_run__isnull=True)[:200]
        return Response(CatalogOfferGapSerializer(gaps, many=True).data)

    @extend_schema(request=CatalogChangeRequestSerializer, responses=CatalogOfferGapSerializer)
    def post(self, request: Request) -> Response:
        seller = current_seller(request, "offer", "manage")
        serializer = CatalogChangeRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        request_type = data["request_type"]
        external_sku = data.get("external_sku") or f"manual-{request_type}-{seller.id}"
        gap = CatalogOfferGap.objects.create(
            seller=seller,
            external_sku=external_sku,
            barcode=data.get("barcode", ""),
            product_name=data.get("product_name") or data["brand_name"],
            source_payload={
                "origin": "seller_catalog_change_request",
                "request_type": request_type,
                "brand_name": data["brand_name"],
                "source_url": data.get("source_url", ""),
                "reason": data["reason"],
            },
            due_at=timezone.now() + timedelta(hours=settings.MARKETPLACE_GAP_SLA_HOURS),
        )
        audit_marketplace(
            actor=request.user,
            action=f"catalog.{request_type}.requested",
            resource=gap,
            request=request,
            reason=data["reason"],
        )
        return Response(CatalogOfferGapSerializer(gap).data, status=status.HTTP_201_CREATED)


class WarehouseListCreateView(APIView):  # type: ignore[misc]
    @extend_schema(responses=WarehouseSerializer(many=True))
    def get(self, request: Request) -> Response:
        seller = current_seller(request, "inventory", "manage")
        return Response(WarehouseSerializer(seller.warehouses.all(), many=True).data)

    @extend_schema(request=WarehouseSerializer, responses=WarehouseSerializer)
    def post(self, request: Request) -> Response:
        seller = current_seller(request, "inventory", "manage")
        serializer = WarehouseSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        warehouse = serializer.save(seller=seller)
        audit_marketplace(
            actor=request.user,
            action="warehouse.created",
            resource=warehouse,
            request=request,
        )
        return Response(WarehouseSerializer(warehouse).data, status=status.HTTP_201_CREATED)


class SellerOfferListCreateView(APIView):  # type: ignore[misc]
    @extend_schema(responses=OfferSerializer(many=True))
    def get(self, request: Request) -> Response:
        seller = current_seller(request, "offer", "manage")
        offers = seller.offers.select_related("sku", "warehouse", "seller").all()
        return Response(OfferSerializer(offers, many=True).data)

    @extend_schema(request=OfferInputSerializer, responses=OfferSerializer)
    def post(self, request: Request) -> Response:
        seller = current_seller(request, "offer", "manage")
        serializer = OfferInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        sku = SKU.objects.filter(pk=data.pop("sku_id")).select_related("product").first()
        warehouse = Warehouse.objects.filter(pk=data.pop("warehouse_id"), seller=seller).first()
        if sku is None or warehouse is None:
            raise NotFound("Catalog SKU or seller warehouse not found")
        offer = marketplace_call(
            create_offer,
            actor=request.user,
            seller=seller,
            sku=sku,
            warehouse=warehouse,
            **data,
        )
        audit_marketplace(
            actor=request.user,
            action="offer.saved",
            resource=offer,
            request=request,
        )
        return Response(OfferSerializer(offer).data, status=status.HTTP_201_CREATED)


class SellerOfferPriceView(APIView):  # type: ignore[misc]
    def _offer(self, request: Request, offer_id: Any) -> Offer:
        seller = current_seller(request, "offer", "manage")
        offer = seller.offers.filter(pk=offer_id).select_related("seller").first()
        if offer is None:
            raise NotFound("Offer not found")
        return offer

    @extend_schema(responses=OfferPriceSerializer(many=True))
    def get(self, request: Request, offer_id: Any) -> Response:
        return Response(OfferPriceSerializer(self._offer(request, offer_id).prices, many=True).data)

    @extend_schema(request=OfferPriceInputSerializer, responses=OfferPriceSerializer)
    def post(self, request: Request, offer_id: Any) -> Response:
        offer = self._offer(request, offer_id)
        serializer = OfferPriceInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        price = marketplace_call(
            schedule_price, actor=request.user, offer=offer, **serializer.validated_data
        )
        audit_marketplace(
            actor=request.user,
            action="offer.price.submitted",
            resource=price,
            request=request,
        )
        return Response(OfferPriceSerializer(price).data, status=status.HTTP_201_CREATED)


class SellerStockView(APIView):  # type: ignore[misc]
    @extend_schema(responses=StockItemSerializer(many=True))
    def get(self, request: Request) -> Response:
        seller = current_seller(request, "inventory", "manage")
        stock = StockItem.objects.filter(warehouse__seller=seller).select_related(
            "warehouse", "sku"
        )
        return Response(StockItemSerializer(stock, many=True).data)

    @extend_schema(request=StockEnsureSerializer, responses=StockItemSerializer)
    def post(self, request: Request) -> Response:
        seller = current_seller(request, "inventory", "manage")
        serializer = StockEnsureSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        warehouse = Warehouse.objects.filter(
            pk=data["warehouse_id"], seller=seller, status=Warehouse.Status.ACTIVE
        ).first()
        sku = SKU.objects.filter(pk=data["sku_id"], published_revision__isnull=False).first()
        if warehouse is None or sku is None:
            raise NotFound("Warehouse or SKU not found")
        stock = marketplace_call(
            ensure_stock,
            actor=request.user,
            seller=seller,
            warehouse=warehouse,
            sku=sku,
            source_label=data["source_label"],
        )
        return Response(StockItemSerializer(stock).data, status=status.HTTP_201_CREATED)


class InventoryAdjustmentView(APIView):  # type: ignore[misc]
    @extend_schema(request=InventoryAdjustmentSerializer, responses=InventoryJournalSerializer)
    def post(self, request: Request) -> Response:
        seller = current_seller(request, "inventory", "manage")
        serializer = InventoryAdjustmentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        stock = StockItem.objects.filter(
            pk=data.pop("stock_item_id"), warehouse__seller=seller
        ).first()
        if stock is None:
            raise NotFound("Stock item not found")
        entry = marketplace_call(adjust_inventory, actor=request.user, stock_item=stock, **data)
        audit_marketplace(
            actor=request.user,
            action="inventory.adjusted",
            resource=entry,
            request=request,
            reason=entry.reason_code,
        )
        return Response(InventoryJournalSerializer(entry).data, status=status.HTTP_201_CREATED)


class InventoryLedgerView(APIView):  # type: ignore[misc]
    @extend_schema(responses=InventoryJournalSerializer(many=True))
    def get(self, request: Request) -> Response:
        seller = current_seller(request, "inventory", "manage")
        entries = InventoryJournal.objects.filter(stock_item__warehouse__seller=seller)
        stock_id = request.query_params.get("stock_item")
        if stock_id:
            entries = entries.filter(stock_item_id=stock_id)
        return Response(InventoryJournalSerializer(entries[:500], many=True).data)


class SellerFeedView(APIView):  # type: ignore[misc]
    @extend_schema(responses=SellerFeedSerializer(many=True))
    def get(self, request: Request) -> Response:
        seller = current_seller(request, "inventory", "manage")
        return Response(SellerFeedSerializer(seller.feeds.all(), many=True).data)

    @extend_schema(request=SellerFeedSerializer, responses=SellerFeedSerializer)
    def post(self, request: Request) -> Response:
        seller = current_seller(request, "inventory", "manage")
        serializer = SellerFeedSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        feed = serializer.save(seller=seller)
        return Response(SellerFeedSerializer(feed).data, status=status.HTTP_201_CREATED)


class SellerFeedRunView(APIView):  # type: ignore[misc]
    @extend_schema(request=FeedRunInputSerializer, responses=SellerFeedRunSerializer)
    def post(self, request: Request, feed_id: Any) -> Response:
        seller = current_seller(request, "inventory", "manage")
        feed = SellerFeed.objects.filter(pk=feed_id, seller=seller).first()
        if feed is None:
            raise NotFound("Feed not found")
        serializer = FeedRunInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        run = marketplace_call(
            ingest_feed_rows,
            feed=feed,
            actor=request.user,
            **serializer.validated_data,
        )
        return Response(SellerFeedRunSerializer(run).data, status=status.HTTP_202_ACCEPTED)


class SellerMemberView(APIView):  # type: ignore[misc]
    @extend_schema(responses=SellerMemberSerializer(many=True))
    def get(self, request: Request) -> Response:
        seller = current_seller(request, "access", "manage")
        return Response(SellerMemberSerializer(seller.members.all(), many=True).data)

    @extend_schema(request=MemberInviteSerializer, responses=SellerMemberSerializer)
    def post(self, request: Request) -> Response:
        seller = current_seller(request, "access", "manage")
        serializer = MemberInviteSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        user = User.objects.filter(pk=data.pop("user_id"), is_active=True).first()
        if user is None:
            raise NotFound("User not found")
        allowed_warehouses = {
            str(item)
            for item in seller.warehouses.filter(id__in=data["warehouse_scopes"]).values_list(
                "id", flat=True
            )
        }
        if len(allowed_warehouses) != len(data["warehouse_scopes"]):
            raise ValidationError("A warehouse scope is outside this seller")
        member, _ = SellerMember.objects.update_or_create(
            seller=seller,
            user=user,
            defaults={
                "role": data["role"],
                "warehouse_scopes": sorted(allowed_warehouses),
                "active": True,
                "accepted_at": timezone.now(),
                "revoked_at": None,
            },
        )
        role_codes: dict[str, str] = {
            SellerMember.Role.OWNER: "seller_owner",
            SellerMember.Role.ADMIN: "seller_owner",
            SellerMember.Role.ORDER: "seller_order_operator",
            SellerMember.Role.INVENTORY: "seller_inventory_manager",
            SellerMember.Role.FINANCE: "seller_finance_manager",
            SellerMember.Role.ANALYST: "seller_analyst",
            SellerMember.Role.SUPPORT: "seller_order_operator",
        }
        iam_role = Role.objects.get(code=role_codes[member.role])
        RoleAssignment.objects.update_or_create(
            user=user,
            role=iam_role,
            scope_type="seller",
            scope_id=str(seller.id),
            defaults={
                "granted_by": request.user,
                "reason": f"Seller team role: {member.role}",
                "suspended_at": None,
                "valid_to": seller.valid_until,
            },
        )
        return Response(SellerMemberSerializer(member).data, status=status.HTTP_201_CREATED)

    @extend_schema(request=dict, responses=None)
    def delete(self, request: Request) -> Response:
        seller = current_seller(request, "access", "manage")
        member_id = request.data.get("member_id")
        member = seller.members.filter(pk=member_id).first()
        if member is None:
            raise NotFound("Member not found")
        if member.user_id == seller.owner_id:
            raise ValidationError("Seller owner cannot be revoked")
        member.active = False
        member.revoked_at = timezone.now()
        member.save(update_fields=("active", "revoked_at", "updated_at"))
        RoleAssignment.objects.filter(
            user=member.user,
            scope_type="seller",
            scope_id=str(seller.id),
        ).update(suspended_at=timezone.now())
        return Response(status=status.HTTP_204_NO_CONTENT)


class MarketplaceConsoleDashboardView(APIView):  # type: ignore[misc]
    @extend_schema(responses=dict)
    def get(self, request: Request) -> Response:
        require_access(request, "seller", "verify")
        now = timezone.now()
        return Response(
            {
                "applications": {
                    row["status"]: row["count"]
                    for row in SellerApplication.objects.values("status").annotate(
                        count=Count("id")
                    )
                },
                "sellers": {
                    row["status"]: row["count"]
                    for row in Seller.objects.values("status").annotate(count=Count("id"))
                },
                "offers_pending": Offer.objects.filter(status=Offer.Status.PENDING_REVIEW).count(),
                "prices_pending": OfferPrice.objects.filter(
                    status=OfferPrice.Status.PENDING_REVIEW
                ).count(),
                "documents_expiring_30d": SellerDocument.objects.filter(
                    status=SellerDocument.Status.VERIFIED,
                    expires_at__lte=timezone.localdate() + timedelta(days=30),
                ).count(),
                "stale_inventory": StockItem.objects.filter(freshness_expires_at__lte=now).count(),
                "catalog_gaps_overdue": CatalogOfferGap.objects.filter(
                    status=CatalogOfferGap.Status.OPEN, due_at__lte=now
                ).count(),
            }
        )


class ConsoleApplicationView(APIView):  # type: ignore[misc]
    @extend_schema(responses=SellerApplicationSerializer(many=True))
    def get(self, request: Request) -> Response:
        require_access(request, "seller", "verify")
        applications = SellerApplication.objects.prefetch_related("documents__upload").all()
        requested_status = request.query_params.get("status")
        if requested_status:
            applications = applications.filter(status=requested_status)
        return Response(SellerApplicationSerializer(applications[:200], many=True).data)


class ConsoleDocumentReviewView(APIView):  # type: ignore[misc]
    @extend_schema(request=ReviewSerializer, responses=SellerDocumentSerializer)
    def post(self, request: Request, document_id: Any) -> Response:
        require_access(request, "seller", "verify")
        serializer = ReviewSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        document = SellerDocument.objects.filter(pk=document_id).first()
        if document is None:
            raise NotFound("Document not found")
        reviewed = marketplace_call(
            review_document,
            document=document,
            reviewer=request.user,
            approve=serializer.validated_data["approve"],
            note=serializer.validated_data.get("note", ""),
        )
        audit_marketplace(
            actor=request.user,
            action="seller.document.reviewed",
            resource=reviewed,
            request=request,
        )
        return Response(SellerDocumentSerializer(reviewed).data)


class ConsoleApplicationDecisionView(APIView):  # type: ignore[misc]
    @extend_schema(request=ApplicationDecisionSerializer, responses=SellerApplicationSerializer)
    def post(self, request: Request, application_id: Any) -> Response:
        require_access(request, "seller", "verify")
        serializer = ApplicationDecisionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        application = SellerApplication.objects.filter(pk=application_id).first()
        if application is None:
            raise NotFound("Application not found")
        reviewed, seller = marketplace_call(
            review_application,
            application=application,
            reviewer=request.user,
            **serializer.validated_data,
        )
        audit_marketplace(
            actor=request.user,
            action=f"seller.application.{serializer.validated_data['decision']}",
            resource=reviewed,
            request=request,
            reason=serializer.validated_data["reason"],
        )
        return Response(
            {
                "application": SellerApplicationSerializer(reviewed).data,
                "seller": SellerSerializer(seller).data if seller else None,
            }
        )


class ConsoleEvidenceView(APIView):  # type: ignore[misc]
    @extend_schema(
        request=MarketplaceEvidenceInputSerializer,
        responses=AuthenticityEvidenceSerializer,
    )
    def post(self, request: Request) -> Response:
        require_access(request, "seller", "verify")
        serializer = MarketplaceEvidenceInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        seller = Seller.objects.filter(pk=data.pop("seller_id")).first()
        if seller is None:
            raise NotFound("Seller not found")
        upload_id = data.pop("upload_id", None)
        upload = None
        if upload_id:
            upload = QuarantinedUpload.objects.filter(
                pk=upload_id,
                status=QuarantinedUpload.Status.CLEAN,
                seller_document__seller=seller,
            ).first()
            if upload is None:
                raise ValidationError("Evidence upload is not a clean seller document")
        reference = data.pop("invoice_reference", "")
        evidence = AuthenticityEvidence.objects.create(
            seller=seller,
            upload=upload,
            invoice_reference_hash=(
                stable_hash(reference, purpose="seller-evidence-reference") if reference else ""
            ),
            **data,
        )
        return Response(
            AuthenticityEvidenceSerializer(evidence).data,
            status=status.HTTP_201_CREATED,
        )


class ConsoleEvidenceReviewView(APIView):  # type: ignore[misc]
    @extend_schema(request=ReviewSerializer, responses=AuthenticityEvidenceSerializer)
    @transaction.atomic
    def post(self, request: Request, evidence_id: Any) -> Response:
        require_access(request, "seller", "verify")
        serializer = ReviewSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        evidence = (
            AuthenticityEvidence.objects.select_for_update()
            .select_related("seller", "upload")
            .filter(pk=evidence_id)
            .first()
        )
        if evidence is None:
            raise NotFound("Evidence not found")
        if evidence.seller.owner_id == request.user.id:
            raise PermissionDenied("Seller owner cannot review their own evidence")
        if evidence.upload and evidence.upload.status != QuarantinedUpload.Status.CLEAN:
            raise ValidationError("Evidence upload has not passed malware scanning")
        evidence.status = (
            AuthenticityEvidence.Status.VERIFIED
            if serializer.validated_data["approve"]
            else AuthenticityEvidence.Status.REJECTED
        )
        evidence.reviewed_by = request.user
        evidence.reviewed_at = timezone.now()
        evidence.review_note = serializer.validated_data.get("note", "")
        evidence.save()
        return Response(AuthenticityEvidenceSerializer(evidence).data)


class ConsoleCapabilityView(APIView):  # type: ignore[misc]
    @extend_schema(request=CapabilityInputSerializer, responses=SellerCapabilitySerializer)
    def post(self, request: Request, seller_id: Any) -> Response:
        require_access(request, "seller", "verify")
        serializer = CapabilityInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        seller = Seller.objects.filter(pk=seller_id).first()
        evidence = AuthenticityEvidence.objects.filter(pk=data.pop("evidence_id")).first()
        if seller is None or evidence is None:
            raise NotFound("Seller or evidence not found")
        capability = marketplace_call(
            grant_capability,
            seller=seller,
            reviewer=request.user,
            evidence=evidence,
            **data,
        )
        return Response(
            SellerCapabilitySerializer(capability).data,
            status=status.HTTP_201_CREATED,
        )


class ConsolePriceReviewView(APIView):  # type: ignore[misc]
    @extend_schema(request=ReviewSerializer, responses=OfferPriceSerializer)
    def post(self, request: Request, price_id: Any) -> Response:
        require_access(request, "seller", "verify")
        serializer = ReviewSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        price = OfferPrice.objects.filter(pk=price_id).first()
        if price is None:
            raise NotFound("Price not found")
        price = marketplace_call(
            review_price,
            price=price,
            reviewer=request.user,
            approve=serializer.validated_data["approve"],
            note=serializer.validated_data.get("note", ""),
        )
        return Response(OfferPriceSerializer(price).data)


class ConsoleOfferActivateView(APIView):  # type: ignore[misc]
    @extend_schema(request=ReviewSerializer, responses=OfferSerializer)
    def post(self, request: Request, offer_id: Any) -> Response:
        require_access(request, "seller", "verify")
        serializer = ReviewSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        if not serializer.validated_data["approve"]:
            offer = Offer.objects.filter(pk=offer_id).first()
            if offer is None:
                raise NotFound("Offer not found")
            offer.status = Offer.Status.REJECTED
            offer.suspension_reason = serializer.validated_data.get("note", "")
            offer.reviewed_by = request.user
            offer.reviewed_at = timezone.now()
            offer.save()
        else:
            offer = Offer.objects.filter(pk=offer_id).first()
            if offer is None:
                raise NotFound("Offer not found")
            offer = marketplace_call(
                activate_offer,
                offer=offer,
                reviewer=request.user,
                note=serializer.validated_data.get("note", ""),
            )
        return Response(OfferSerializer(offer).data)


class ConsoleSellerSuspendView(APIView):  # type: ignore[misc]
    @extend_schema(request=SuspendSerializer, responses=SellerSerializer)
    def post(self, request: Request, seller_id: Any) -> Response:
        require_access(request, "seller", "verify")
        serializer = SuspendSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        seller = Seller.objects.filter(pk=seller_id).first()
        if seller is None:
            raise NotFound("Seller not found")
        seller = marketplace_call(
            suspend_seller,
            seller=seller,
            actor=request.user,
            reason=serializer.validated_data["reason"],
        )
        audit_marketplace(
            actor=request.user,
            action="seller.suspended",
            resource=seller,
            request=request,
            reason=serializer.validated_data["reason"],
        )
        return Response(SellerSerializer(seller).data)


class ConsoleCatalogGapView(APIView):  # type: ignore[misc]
    @extend_schema(responses=CatalogOfferGapSerializer(many=True))
    def get(self, request: Request) -> Response:
        require_access(request, "seller", "verify")
        gaps = CatalogOfferGap.objects.select_related("seller").all()[:500]
        return Response(CatalogOfferGapSerializer(gaps, many=True).data)


class ConsoleSellerPortfolioView(APIView):  # type: ignore[misc]
    @extend_schema(responses=SellerSerializer(many=True))
    def get(self, request: Request) -> Response:
        require_access(request, "seller", "verify")
        sellers = Seller.objects.select_related("application").prefetch_related(
            "capabilities", "documents", "members"
        )
        payload = []
        for seller in sellers[:300]:
            item = dict(SellerSerializer(seller).data)
            item.update(
                {
                    "capabilities": SellerCapabilitySerializer(
                        seller.capabilities.all(), many=True
                    ).data,
                    "verified_documents": seller.documents.filter(
                        status=SellerDocument.Status.VERIFIED
                    ).count(),
                    "team_members": seller.members.filter(active=True).count(),
                    "active_offers": seller.offers.filter(status=Offer.Status.ACTIVE).count(),
                }
            )
            payload.append(item)
        return Response(payload)


class ConsoleOfferQueueView(APIView):  # type: ignore[misc]
    @extend_schema(responses=dict)
    def get(self, request: Request) -> Response:
        require_access(request, "seller", "verify")
        offers = Offer.objects.select_related("seller", "sku", "warehouse").exclude(
            status=Offer.Status.ARCHIVED
        )[:500]
        payload = []
        for offer in offers:
            stock = StockItem.objects.filter(warehouse=offer.warehouse, sku=offer.sku).first()
            payload.append(
                {
                    "offer": OfferSerializer(offer).data,
                    "prices": OfferPriceSerializer(offer.prices.all(), many=True).data,
                    "stock": StockItemSerializer(stock).data if stock else None,
                }
            )
        return Response(payload)


class ConsoleSellerRevalidateView(APIView):  # type: ignore[misc]
    @extend_schema(request=RevalidationSerializer, responses=SellerSerializer)
    def post(self, request: Request, seller_id: Any) -> Response:
        require_access(request, "seller", "verify")
        serializer = RevalidationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        seller = Seller.objects.filter(pk=seller_id).first()
        if seller is None:
            raise NotFound("Seller not found")
        seller = marketplace_call(
            revalidate_seller,
            seller=seller,
            reviewer=request.user,
            note=serializer.validated_data["note"],
        )
        return Response(SellerSerializer(seller).data)


class ConsoleAppealView(APIView):  # type: ignore[misc]
    @extend_schema(responses=dict)
    def get(self, request: Request) -> Response:
        require_access(request, "seller", "verify")
        appeals = SellerAppeal.objects.select_related(
            "application", "seller", "requester", "reviewer"
        ).all()[:300]
        return Response(
            [
                {
                    "id": item.id,
                    "application_id": item.application_id,
                    "seller_id": item.seller_id,
                    "requester_id": item.requester_id,
                    "reason": item.reason,
                    "status": item.status,
                    "reviewer_id": item.reviewer_id,
                    "decision": item.decision,
                    "decided_at": item.decided_at,
                }
                for item in appeals
            ]
        )


class ConsoleAppealDecisionView(APIView):  # type: ignore[misc]
    @extend_schema(request=AppealDecisionSerializer, responses=dict)
    @transaction.atomic
    def post(self, request: Request, appeal_id: Any) -> Response:
        require_access(request, "seller", "verify")
        serializer = AppealDecisionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        appeal = (
            SellerAppeal.objects.select_for_update()
            .filter(pk=appeal_id, status=SellerAppeal.Status.OPEN)
            .first()
        )
        if appeal is None:
            raise NotFound("Open appeal not found")
        if appeal.requester_id == request.user.id:
            raise PermissionDenied("Requester cannot decide their own appeal")
        appeal.status = serializer.validated_data["decision"]
        appeal.reviewer = request.user
        appeal.decision = serializer.validated_data["note"]
        appeal.decided_at = timezone.now()
        appeal.save()
        return Response({"id": appeal.id, "status": appeal.status})


class ConsoleCatalogGapDecisionView(APIView):  # type: ignore[misc]
    @extend_schema(request=GapDecisionSerializer, responses=CatalogOfferGapSerializer)
    def post(self, request: Request, gap_id: Any) -> Response:
        require_access(request, "seller", "verify")
        serializer = GapDecisionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        gap = CatalogOfferGap.objects.filter(pk=gap_id).first()
        if gap is None:
            raise NotFound("Catalog gap not found")
        gap.status = serializer.validated_data["status"]
        gap.resolution = serializer.validated_data["resolution"]
        gap.owner = request.user
        gap.save(update_fields=("status", "resolution", "owner", "updated_at"))
        return Response(CatalogOfferGapSerializer(gap).data)
