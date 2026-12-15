from __future__ import annotations

from collections.abc import Callable
from typing import Any

from drf_spectacular.utils import OpenApiParameter, extend_schema
from rest_framework import status
from rest_framework.exceptions import NotFound, PermissionDenied, ValidationError
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from catalog.models import SKU
from commerce.extensions import (
    active_shipping_tariffs,
    create_cod_order,
    create_credit_application,
    installment_quotes,
    payment_options,
    save_for_later,
    saved_for_later_payload,
    validate_promotion,
    verify_zarinpal,
)
from commerce.models import (
    BundleDefinition,
    CheckoutSession,
    CreditApplication,
    CreditDecision,
    GiftWrapOption,
    Order,
    PaymentIntent,
    PaymentProviderConfig,
    PreorderCampaign,
    Promotion,
    ReconciliationRun,
    SavedForLaterItem,
    ShippingRate,
    WaitlistEntry,
    WebhookInbox,
)
from commerce.services import (
    CommerceError,
    add_bundle,
    add_cart_line,
    cart_payload,
    checkout_documents,
    checkout_payload,
    commerce_dashboard,
    confirm_checkout,
    create_checkout,
    create_or_get_cart,
    create_payment_intent,
    join_waitlist,
    merge_guest_cart,
    order_payload,
    payment_payload,
    process_payment_webhook,
    reconcile_sandbox,
    remove_cart_line,
    resolve_cart,
    shipping_options,
    simulate_sandbox_payment,
    update_cart_line,
)
from marketplace.models import Seller, SellerMember
from operations.api.permissions import HasAnyOperationPermission

from .serializers import (
    BundleInputSerializer,
    CartCreateSerializer,
    CartLineInputSerializer,
    CartLineUpdateSerializer,
    CartMergeSerializer,
    CartOutputSerializer,
    CheckoutConfirmSerializer,
    CheckoutDocumentsOutputSerializer,
    CheckoutInputSerializer,
    CheckoutOutputSerializer,
    CommerceDashboardOutputSerializer,
    CommerceGenericOutputSerializer,
    CommerceOptionsOutputSerializer,
    CreditApplicationInputSerializer,
    InstallmentDecisionInputSerializer,
    InstallmentQuoteInputSerializer,
    OrderListOutputSerializer,
    OrderOutputSerializer,
    PaymentIntentInputSerializer,
    PaymentOutputSerializer,
    PaymentProviderConfigInputSerializer,
    PromotionValidationInputSerializer,
    ReconciliationInputSerializer,
    ReconciliationOutputSerializer,
    SandboxPaymentSerializer,
    SavedForLaterInputSerializer,
    ShippingOptionsInputSerializer,
    ShippingOptionsOutputSerializer,
    WaitlistInputSerializer,
    WaitlistListOutputSerializer,
    WaitlistOutputSerializer,
    WebhookOutputSerializer,
    WebhookSerializer,
)

CART_TOKEN_PARAMETER = OpenApiParameter(
    name="X-Cart-Token",
    type=str,
    location=OpenApiParameter.HEADER,
    required=False,
    description="Opaque guest-cart capability returned only when a guest cart is created.",
)
IDEMPOTENCY_PARAMETER = OpenApiParameter(
    name="Idempotency-Key",
    type=str,
    location=OpenApiParameter.HEADER,
    required=True,
    description="Unique operation key bound to the canonical request payload.",
)
PAYMENT_SIGNATURE_PARAMETER = OpenApiParameter(
    name="X-Payment-Signature",
    type=str,
    location=OpenApiParameter.HEADER,
    required=True,
    description="Provider signature over the canonical webhook payload.",
)
SELLER_ID_PARAMETER = OpenApiParameter(
    name="X-Seller-ID",
    type=str,
    location=OpenApiParameter.HEADER,
    required=False,
    description="Requested seller workspace; membership is always resolved server-side.",
)


def commerce_call(command: Callable[..., Any], **kwargs: Any) -> Any:
    try:
        return command(**kwargs)
    except CommerceError as error:
        detail: dict[str, Any] = {"code": error.code, "message": str(error)}
        if error.details is not None:
            detail["details"] = error.details
        raise ValidationError(detail) from error


def require_recent_mfa(request: Request) -> None:
    if not getattr(request.auth, "mfa_verified_at", None):
        raise PermissionDenied("A recently MFA-verified session is required")


def guest_token(request: Request) -> str:
    return str(request.headers.get("X-Cart-Token", "")).strip()


def request_cart(request: Request, *, for_update: bool = False) -> Any:
    return commerce_call(
        resolve_cart,
        user=request.user,
        guest_token=guest_token(request),
        for_update=for_update,
    )


def owned_checkout(request: Request, checkout_id: Any) -> CheckoutSession:
    checkout = CheckoutSession.objects.select_related("cart").filter(pk=checkout_id).first()
    if checkout is None:
        raise NotFound("Checkout was not found")
    if request.user.is_authenticated and checkout.user_id == request.user.id:
        return checkout
    token = guest_token(request)
    if token and checkout.cart.guest_token_hash:
        from commerce.services import cart_token_hash

        if checkout.cart.guest_token_hash == cart_token_hash(token):
            return checkout
    raise NotFound("Checkout was not found")


def owned_payment(request: Request, payment_id: Any) -> PaymentIntent:
    intent = (
        PaymentIntent.objects.select_related("checkout__cart", "order")
        .filter(pk=payment_id)
        .first()
    )
    if intent is None:
        raise NotFound("Payment was not found")
    owned_checkout(request, intent.checkout_id)
    return intent


def owned_order(request: Request, public_number: str) -> Order:
    order = (
        Order.objects.prefetch_related(
            "seller_orders__seller", "seller_orders__lines", "transitions"
        )
        .filter(public_number=public_number)
        .first()
    )
    if order is None:
        raise NotFound("Order was not found")
    if request.user.is_authenticated and order.user_id == request.user.id:
        return order
    token = guest_token(request)
    if token and order.guest_access_hash:
        from commerce.services import cart_token_hash

        if order.guest_access_hash == cart_token_hash(token):
            return order
    raise NotFound("Order was not found")


class CartView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(request=CartCreateSerializer, responses={201: CartOutputSerializer})
    def post(self, request: Request) -> Response:
        serializer = CartCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        cart, token = create_or_get_cart(
            user=request.user, currency=serializer.validated_data["currency"]
        )
        response = cart_payload(cart)
        if token:
            response["guest_token"] = token
        return Response(response, status=status.HTTP_201_CREATED)

    @extend_schema(parameters=[CART_TOKEN_PARAMETER], responses=CartOutputSerializer)
    def get(self, request: Request) -> Response:
        return Response(cart_payload(request_cart(request)))


class CartLineCreateView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(
        parameters=[CART_TOKEN_PARAMETER],
        request=CartLineInputSerializer,
        responses={201: CartOutputSerializer},
    )
    def post(self, request: Request) -> Response:
        serializer = CartLineInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        cart = request_cart(request)
        commerce_call(add_cart_line, cart=cart, **serializer.validated_data)
        cart.refresh_from_db()
        return Response(cart_payload(cart), status=status.HTTP_201_CREATED)


class CartLineDetailView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(
        parameters=[CART_TOKEN_PARAMETER],
        request=CartLineUpdateSerializer,
        responses=CartOutputSerializer,
    )
    def patch(self, request: Request, line_id: Any) -> Response:
        serializer = CartLineUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        cart = request_cart(request)
        commerce_call(
            update_cart_line,
            cart=cart,
            line_id=line_id,
            quantity=serializer.validated_data["quantity"],
        )
        cart.refresh_from_db()
        return Response(cart_payload(cart))

    @extend_schema(parameters=[CART_TOKEN_PARAMETER], responses={204: None})
    def delete(self, request: Request, line_id: Any) -> Response:
        commerce_call(remove_cart_line, cart=request_cart(request), line_id=line_id)
        return Response(status=status.HTTP_204_NO_CONTENT)


class CartBundleView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(
        parameters=[CART_TOKEN_PARAMETER],
        request=BundleInputSerializer,
        responses={201: CartOutputSerializer},
    )
    def post(self, request: Request) -> Response:
        serializer = BundleInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        commerce_call(
            add_bundle,
            cart=request_cart(request),
            bundle_id=data["bundle_id"],
            offers={str(key): str(value) for key, value in data["offers"].items()},
        )
        return Response(cart_payload(request_cart(request)), status=status.HTTP_201_CREATED)


class CartMergeView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=CartMergeSerializer, responses=CartOutputSerializer)
    def post(self, request: Request) -> Response:
        serializer = CartMergeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        cart = commerce_call(merge_guest_cart, user=request.user, **serializer.validated_data)
        return Response(cart_payload(cart))


class ShippingOptionsView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(
        parameters=[CART_TOKEN_PARAMETER],
        request=ShippingOptionsInputSerializer,
        responses=ShippingOptionsOutputSerializer,
    )
    def post(self, request: Request) -> Response:
        serializer = ShippingOptionsInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = commerce_call(
            shipping_options,
            cart=request_cart(request),
            address=serializer.validated_data["address"],
        )
        return Response(result)


class CheckoutDocumentsView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(responses=CheckoutDocumentsOutputSerializer)
    def get(self, request: Request) -> Response:
        return Response({"documents": checkout_documents()})


class CheckoutCreateView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(
        parameters=[CART_TOKEN_PARAMETER, IDEMPOTENCY_PARAMETER],
        request=CheckoutInputSerializer,
        responses={201: CheckoutOutputSerializer},
    )
    def post(self, request: Request) -> Response:
        serializer = CheckoutInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        key = request.headers.get("Idempotency-Key", "").strip()
        if not key or len(key) > 128:
            raise ValidationError({"idempotency_key": "A valid Idempotency-Key is required"})
        checkout = commerce_call(
            create_checkout,
            cart=request_cart(request),
            actor=request.user,
            payload=serializer.validated_data,
            idempotency_key=key,
        )
        return Response(checkout_payload(checkout), status=status.HTTP_201_CREATED)


class CheckoutDetailView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(parameters=[CART_TOKEN_PARAMETER], responses=CheckoutOutputSerializer)
    def get(self, request: Request, checkout_id: Any) -> Response:
        return Response(checkout_payload(owned_checkout(request, checkout_id)))


class CheckoutConfirmView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(
        parameters=[CART_TOKEN_PARAMETER],
        request=CheckoutConfirmSerializer,
        responses=CheckoutOutputSerializer,
    )
    def post(self, request: Request, checkout_id: Any) -> Response:
        serializer = CheckoutConfirmSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        checkout = commerce_call(
            confirm_checkout,
            checkout=owned_checkout(request, checkout_id),
            actor=request.user,
            accepted_documents=serializer.validated_data["accepted_documents"],
        )
        return Response(checkout_payload(checkout))


class PaymentIntentCreateView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(
        parameters=[CART_TOKEN_PARAMETER, IDEMPOTENCY_PARAMETER],
        request=PaymentIntentInputSerializer,
        responses={201: PaymentOutputSerializer},
    )
    def post(self, request: Request, checkout_id: Any) -> Response:
        serializer = PaymentIntentInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        key = request.headers.get("Idempotency-Key", "").strip()
        if not key or len(key) > 128:
            raise ValidationError({"idempotency_key": "A valid Idempotency-Key is required"})
        intent, token = commerce_call(
            create_payment_intent,
            checkout=owned_checkout(request, checkout_id),
            actor=request.user,
            provider=serializer.validated_data["provider"],
            idempotency_key=key,
        )
        return Response(payment_payload(intent, token), status=status.HTTP_201_CREATED)


class PaymentDetailView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(parameters=[CART_TOKEN_PARAMETER], responses=PaymentOutputSerializer)
    def get(self, request: Request, payment_id: Any) -> Response:
        return Response(payment_payload(owned_payment(request, payment_id)))


class SandboxPaymentView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(request=SandboxPaymentSerializer, responses=PaymentOutputSerializer)
    def post(self, request: Request) -> Response:
        serializer = SandboxPaymentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        intent = commerce_call(simulate_sandbox_payment, **serializer.validated_data)
        return Response(payment_payload(intent))


class PaymentWebhookView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)
    authentication_classes: tuple[Any, ...] = ()

    @extend_schema(
        parameters=[PAYMENT_SIGNATURE_PARAMETER],
        request=WebhookSerializer,
        responses={200: WebhookOutputSerializer, 400: WebhookOutputSerializer},
    )
    def post(self, request: Request, provider: str) -> Response:
        serializer = WebhookSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        inbox, intent, duplicate = commerce_call(
            process_payment_webhook,
            provider=provider,
            payload=serializer.validated_data,
            signature=request.headers.get("X-Payment-Signature", ""),
        )
        response_status = (
            status.HTTP_200_OK
            if inbox.status == inbox.Status.PROCESSED
            else status.HTTP_400_BAD_REQUEST
        )
        return Response(
            {
                "event_id": inbox.external_event_id,
                "status": inbox.status,
                "duplicate": duplicate,
                "payment": payment_payload(intent) if intent else None,
            },
            status=response_status,
        )


class OrderListView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(operation_id="commerce_customer_order_list", responses=OrderListOutputSerializer)
    def get(self, request: Request) -> Response:
        orders = Order.objects.filter(user=request.user).prefetch_related(
            "seller_orders__seller", "seller_orders__lines", "transitions"
        )
        return Response({"results": [order_payload(item) for item in orders]})


class OrderDetailView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(
        operation_id="commerce_customer_order_retrieve",
        parameters=[CART_TOKEN_PARAMETER],
        responses=OrderOutputSerializer,
    )
    def get(self, request: Request, public_number: str) -> Response:
        return Response(order_payload(owned_order(request, public_number)))


class WaitlistView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=WaitlistInputSerializer, responses={201: WaitlistOutputSerializer})
    def post(self, request: Request) -> Response:
        serializer = WaitlistInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        sku = SKU.objects.filter(pk=data.pop("sku_id")).first()
        if sku is None:
            raise NotFound("SKU was not found")
        entry = commerce_call(join_waitlist, user=request.user, sku=sku, **data)
        return Response(
            {"id": str(entry.id), "status": entry.status},
            status=status.HTTP_201_CREATED,
        )

    @extend_schema(responses=WaitlistListOutputSerializer)
    def get(self, request: Request) -> Response:
        entries = WaitlistEntry.objects.filter(user=request.user).select_related("sku")
        return Response(
            {
                "results": [
                    {
                        "id": str(item.id),
                        "sku_id": str(item.sku_id),
                        "sku_name": item.sku.name,
                        "market": item.market,
                        "status": item.status,
                    }
                    for item in entries
                ]
            }
        )


class CommerceOptionsView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(responses=CommerceOptionsOutputSerializer)
    def get(self, request: Request) -> Response:
        return Response(
            {
                "bundles": list(
                    BundleDefinition.objects.filter(status="active").values(
                        "id", "code", "name", "components", "discount_bps"
                    )
                ),
                "gift_wrap": list(
                    GiftWrapOption.objects.filter(active=True).values(
                        "id", "code", "name", "amount_minor", "currency"
                    )
                ),
                "preorders": list(
                    PreorderCampaign.objects.filter(status="active").values(
                        "id",
                        "offer_id",
                        "capacity",
                        "reserved",
                        "promised_from",
                        "promised_until",
                        "payment_policy",
                        "cancellation_policy",
                    )
                ),
            }
        )


class CommerceDashboardView(APIView):  # type: ignore[misc]
    permission_classes = (IsAdminUser,)

    @extend_schema(responses=CommerceDashboardOutputSerializer)
    def get(self, request: Request) -> Response:
        return Response(commerce_dashboard())


class CommerceOperationsView(APIView):  # type: ignore[misc]
    permission_classes = (IsAdminUser,)

    @extend_schema(responses=dict)
    def get(self, request: Request) -> Response:
        checkouts = CheckoutSession.objects.select_related("cart").order_by("-created_at")[:20]
        payments = PaymentIntent.objects.select_related("order").order_by("-created_at")[:20]
        orders = Order.objects.prefetch_related(
            "seller_orders__seller", "seller_orders__lines", "transitions"
        ).order_by("-placed_at")[:20]
        return Response(
            {
                "dashboard": commerce_dashboard(),
                "checkouts": [
                    {
                        "id": str(item.id),
                        "status": item.status,
                        "currency": item.currency,
                        "total_minor": item.total_minor,
                        "line_count": item.lines.count(),
                        "expires_at": item.expires_at,
                        "created_at": item.created_at,
                    }
                    for item in checkouts
                ],
                "payments": [
                    {
                        "id": str(item.id),
                        "reference": item.public_reference,
                        "status": item.status,
                        "amount_minor": item.amount_minor,
                        "currency": item.currency,
                        "failure_code": item.failure_code,
                        "order_number": (
                            item.order.public_number if item.order is not None else None
                        ),
                        "created_at": item.created_at,
                    }
                    for item in payments
                ],
                "orders": [order_payload(item) for item in orders],
                "promotions": list(
                    Promotion.objects.order_by("priority", "code").values(
                        "id",
                        "code",
                        "name",
                        "scope",
                        "funding",
                        "status",
                        "budget_minor",
                        "consumed_budget_minor",
                        "starts_at",
                        "ends_at",
                    )
                ),
                "shipping_rates": [
                    {
                        "id": str(item.id),
                        "service": item.service.name,
                        "zone": item.zone.name,
                        "seller_id": str(item.seller_id) if item.seller_id else None,
                        "currency": item.currency,
                        "base_minor": item.base_minor,
                        "per_item_minor": item.per_item_minor,
                        "active": item.active,
                    }
                    for item in ShippingRate.objects.select_related("service", "zone", "seller")
                ],
                "webhook_inbox": list(
                    WebhookInbox.objects.order_by("-received_at")[:20].values(
                        "external_event_id",
                        "provider",
                        "signature_status",
                        "status",
                        "error_code",
                        "received_at",
                    )
                ),
                "reconciliation": list(
                    ReconciliationRun.objects.order_by("-statement_date")[:20].values(
                        "id",
                        "provider",
                        "statement_date",
                        "status",
                        "expected_count",
                        "matched_count",
                        "variance_count",
                    )
                ),
                "privacy_notice": (
                    "Customer address, phone, gift message and payment instrument data are "
                    "excluded from this operations projection."
                ),
            }
        )


class SellerOrderListView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(parameters=[SELLER_ID_PARAMETER], responses=OrderListOutputSerializer)
    def get(self, request: Request) -> Response:
        requested = request.headers.get("X-Seller-ID", "").strip()
        membership = SellerMember.objects.filter(user=request.user, active=True)
        if requested:
            membership = membership.filter(seller_id=requested)
        seller_id = membership.values_list("seller_id", flat=True).first()
        if seller_id is None:
            raise PermissionDenied("An active seller membership is required")
        seller = Seller.objects.get(pk=seller_id)
        orders = Order.objects.filter(seller_orders__seller=seller).distinct()
        return Response({"results": [order_payload(item, seller=seller) for item in orders]})


class ReconciliationView(APIView):  # type: ignore[misc]
    permission_classes = (IsAdminUser,)

    @extend_schema(request=ReconciliationInputSerializer, responses=ReconciliationOutputSerializer)
    def post(self, request: Request) -> Response:
        serializer = ReconciliationInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        run = reconcile_sandbox(actor=request.user, **serializer.validated_data)
        return Response(
            {
                "id": str(run.id),
                "status": run.status,
                "expected_count": run.expected_count,
                "matched_count": run.matched_count,
                "variance_count": run.variance_count,
            }
        )


class SavedForLaterView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(responses=CommerceGenericOutputSerializer)
    def get(self, request: Request) -> Response:
        return Response({"results": saved_for_later_payload(request.user)})

    @extend_schema(
        request=SavedForLaterInputSerializer, responses=CommerceGenericOutputSerializer
    )
    def post(self, request: Request) -> Response:
        serializer = SavedForLaterInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = commerce_call(save_for_later, user=request.user, **serializer.validated_data)
        return Response(
            {
                "id": str(item.id),
                "offer_id": str(item.offer_id),
                "quantity": item.quantity,
                "snapshot": item.selected_snapshot,
            },
            status=status.HTTP_201_CREATED,
        )


class SavedForLaterDetailView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(responses={204: None})
    def delete(self, request: Request, item_id: Any) -> Response:
        deleted, _ = SavedForLaterItem.objects.filter(pk=item_id, user=request.user).delete()
        if not deleted:
            raise NotFound("Saved item was not found")
        return Response(status=status.HTTP_204_NO_CONTENT)


class PromotionValidationView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(
        request=PromotionValidationInputSerializer, responses=CommerceGenericOutputSerializer
    )
    def post(self, request: Request) -> Response:
        serializer = PromotionValidationInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = commerce_call(
            validate_promotion,
            user=request.user if request.user.is_authenticated else None,
            **serializer.validated_data,
        )
        return Response(result)


class CheckoutPaymentOptionsView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(parameters=[CART_TOKEN_PARAMETER], responses=CommerceGenericOutputSerializer)
    def get(self, request: Request, checkout_id: Any) -> Response:
        checkout = owned_checkout(request, checkout_id)
        return Response({"results": payment_options(checkout)})


class CashOnDeliveryView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=None, responses={201: OrderOutputSerializer})
    def post(self, request: Request, checkout_id: Any) -> Response:
        checkout = owned_checkout(request, checkout_id)
        order = commerce_call(create_cod_order, checkout=checkout, actor=request.user)
        return Response(order_payload(order), status=status.HTTP_201_CREATED)


class InstallmentQuoteView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(
        request=InstallmentQuoteInputSerializer, responses=CommerceGenericOutputSerializer
    )
    def post(self, request: Request) -> Response:
        serializer = InstallmentQuoteInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response({"results": installment_quotes(**serializer.validated_data)})


class CreditApplicationView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(responses=CommerceGenericOutputSerializer)
    def get(self, request: Request) -> Response:
        results = CreditApplication.objects.filter(user=request.user).select_related("provider")
        return Response(
            {
                "results": [
                    {
                        "id": str(item.id),
                        "public_number": item.public_number,
                        "provider": item.provider.code,
                        "requested_limit_minor": item.requested_limit_minor,
                        "currency": item.currency,
                        "status": item.status,
                        "risk_score": item.risk_score,
                        "created_at": item.created_at,
                    }
                    for item in results
                ]
            }
        )

    @extend_schema(
        request=CreditApplicationInputSerializer, responses=CommerceGenericOutputSerializer
    )
    def post(self, request: Request) -> Response:
        serializer = CreditApplicationInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        application = commerce_call(
            create_credit_application, user=request.user, **serializer.validated_data
        )
        return Response(
            {
                "id": str(application.id),
                "public_number": application.public_number,
                "status": application.status,
            },
            status=status.HTTP_201_CREATED,
        )


class ZarinpalCallbackView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)
    authentication_classes: tuple[type, ...] = ()

    @extend_schema(responses=PaymentOutputSerializer)
    def get(self, request: Request) -> Response:
        authority = str(request.query_params.get("Authority", ""))
        provider_status = str(request.query_params.get("Status", ""))
        if not authority:
            raise ValidationError({"code": "authority_required"})
        intent = commerce_call(
            verify_zarinpal, authority=authority, status=provider_status
        )
        return Response(payment_payload(intent))


class ConsolePaymentProviderView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("payment:manage", "system:manage")

    @extend_schema(responses=CommerceGenericOutputSerializer)
    def get(self, request: Request) -> Response:
        return Response(
            {
                "results": list(
                    PaymentProviderConfig.objects.order_by("code").values(
                        "id",
                        "code",
                        "display_name",
                        "enabled",
                        "sandbox",
                        "credential_reference",
                        "public_settings",
                        "supported_methods",
                        "health",
                        "last_health_check_at",
                    )
                )
            }
        )

    @extend_schema(
        request=PaymentProviderConfigInputSerializer,
        responses=CommerceGenericOutputSerializer,
    )
    def post(self, request: Request) -> Response:
        require_recent_mfa(request)
        serializer = PaymentProviderConfigInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = dict(serializer.validated_data)
        code = data.pop("code")
        if data["enabled"] and code == "zarinpal" and not data.get("credential_reference"):
            raise ValidationError(
                {"credential_reference": "Enabled Zarinpal requires a secret reference"}
            )
        provider, _ = PaymentProviderConfig.objects.update_or_create(
            code=code,
            defaults={**data, "changed_by": request.user},
        )
        return Response(
            {"id": str(provider.id), "code": provider.code, "enabled": provider.enabled}
        )


class ConsoleCreditDecisionView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("installment:review", "finance:reconcile")

    @extend_schema(
        request=InstallmentDecisionInputSerializer,
        responses=CommerceGenericOutputSerializer,
    )
    def post(self, request: Request, application_id: Any) -> Response:
        require_recent_mfa(request)
        serializer = InstallmentDecisionInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        if not serializer.validated_data["mfa_verified"]:
            raise PermissionDenied("MFA verification is required for credit decisions")
        application = CreditApplication.objects.filter(pk=application_id).first()
        if application is None:
            raise NotFound("Credit application was not found")
        if hasattr(application, "decision"):
            raise ValidationError({"code": "decision_already_recorded"})
        decision = CreditDecision.objects.create(
            application=application, decided_by=request.user, **serializer.validated_data
        )
        application.status = (
            CreditApplication.Status.APPROVED
            if decision.decision == "approved"
            else CreditApplication.Status.REJECTED
        )
        application.save(update_fields=("status", "updated_at"))
        return Response({"id": str(decision.id), "status": application.status})


class ConsoleShippingTariffView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("shipping:manage", "system:manage")

    @extend_schema(responses=CommerceGenericOutputSerializer)
    def get(self, request: Request) -> Response:
        return Response({"results": active_shipping_tariffs()})
