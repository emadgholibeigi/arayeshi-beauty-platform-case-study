from __future__ import annotations

from typing import Any

from django.db.models import Avg, Q
from django.utils import timezone
from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.exceptions import NotFound, ValidationError
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from catalog.models import SKU, Product
from commerce.models import OrderLine
from engagement.models import (
    CareReminder,
    FeedbackCase,
    ProductQuestion,
    Review,
    VisualCalibration,
    VisualSession,
)
from engagement.services import (
    EngagementError,
    add_visual_match,
    appeal_review,
    create_care_reminder,
    create_visual_session,
    delete_visual_session,
    log_product_experience,
    moderate_review,
    report_review,
    respond_to_review,
    save_visual_look,
    stop_care_reminder,
    submit_answer,
    submit_feedback,
    submit_question,
    submit_review,
    vote_review,
)
from marketplace.models import Seller
from operations.api.permissions import HasAnyOperationPermission
from operations.models import Routine

from .serializers import (
    AnswerInputSerializer,
    CareReminderInputSerializer,
    ExperienceInputSerializer,
    FeedbackInputSerializer,
    FreeFormOutputSerializer,
    ModerationInputSerializer,
    ProductReviewInputSerializer,
    QuestionInputSerializer,
    ReportInputSerializer,
    ReviewAppealInputSerializer,
    ReviewResponseInputSerializer,
    SavedLookInputSerializer,
    VisualMatchInputSerializer,
    VisualSessionInputSerializer,
    VoteInputSerializer,
)


def call(command: Any, **kwargs: Any) -> Any:
    try:
        return command(**kwargs)
    except EngagementError as error:
        raise ValidationError({"code": error.code, "message": str(error)}) from error


def review_payload(review: Review, *, internal: bool = False) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "id": str(review.id),
        "product_id": str(review.product_id),
        "sku_id": str(review.sku_id) if review.sku_id else None,
        "rating": review.rating,
        "dimensions": review.dimensions,
        "body": review.body,
        "usage_days": review.usage_days,
        "verified_purchase": review.verified_purchase,
        "status": review.status,
        "helpful_count": review.helpful_count,
        "published_at": review.published_at,
        "responses": list(
            review.responses.filter(status="published").values("seller_id", "body", "published_at")
        ),
    }
    if internal:
        payload.update(
            {
                "moderation_labels": review.moderation_labels,
                "reports": review.reports.filter(status="open").count(),
                "appeals": review.appeals.filter(status="submitted").count(),
            }
        )
    return payload


def question_payload(question: ProductQuestion) -> dict[str, Any]:
    return {
        "id": str(question.id),
        "body": question.body,
        "published_at": question.published_at,
        "answers": list(
            question.answers.filter(status="published").values(
                "id", "identity_label", "seller_id", "body", "citations", "published_at"
            )
        ),
    }


class ProductReviewView(APIView):  # type: ignore[misc]
    def get_permissions(self) -> list[Any]:
        return [AllowAny()] if self.request.method == "GET" else [IsAuthenticated()]

    @extend_schema(operation_id="engagement_reviews_list", responses=FreeFormOutputSerializer)
    def get(self, request: Request, product_slug: str) -> Response:
        product = Product.objects.filter(
            slug=product_slug, published_revision__isnull=False
        ).first()
        if product is None:
            raise NotFound("Product was not found")
        items = Review.objects.filter(
            product=product, status=Review.Status.PUBLISHED
        ).prefetch_related("responses")
        count = items.count()
        summary = None
        if count >= 5:
            summary = {
                "review_count": count,
                "average_rating": items.aggregate(value=Avg("rating"))["value"],
                "limitations": "خلاصه فقط بازتاب نظر کاربران است و ادعای رسمی یا پزشکی نیست.",
                "source_review_ids": list(items.values_list("id", flat=True)[:100]),
            }
        return Response(
            {"results": [review_payload(item) for item in items[:100]], "summary": summary}
        )

    @extend_schema(
        operation_id="engagement_reviews_create",
        request=ProductReviewInputSerializer,
        responses={201: FreeFormOutputSerializer},
    )
    def post(self, request: Request, product_slug: str) -> Response:
        serializer = ProductReviewInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        product = Product.objects.filter(slug=product_slug).first()
        if product is None:
            raise NotFound("Product was not found")
        sku = SKU.objects.filter(pk=data.get("sku_id"), product=product).first()
        order_line = OrderLine.objects.filter(pk=data.get("order_line_id")).first()
        review = call(
            submit_review,
            user=request.user,
            product=product,
            sku=sku,
            order_line=order_line,
            rating=data["rating"],
            dimensions=data.get("dimensions", {}),
            body=data["body"],
            usage_days=data["usage_days"],
            self_reported_context=data.get("self_reported_context", {}),
        )
        return Response(review_payload(review), status=status.HTTP_201_CREATED)


class ReviewVoteView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=VoteInputSerializer, responses=FreeFormOutputSerializer)
    def post(self, request: Request, review_id: Any) -> Response:
        serializer = VoteInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        review = Review.objects.filter(pk=review_id).first()
        if review is None:
            raise NotFound("Review was not found")
        review = call(
            vote_review,
            review=review,
            user=request.user,
            helpful=serializer.validated_data["helpful"],
            fingerprint=serializer.validated_data.get("device_fingerprint", ""),
        )
        return Response({"id": str(review.id), "helpful_count": review.helpful_count})


class ReviewReportView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=ReportInputSerializer, responses={201: FreeFormOutputSerializer})
    def post(self, request: Request, review_id: Any) -> Response:
        serializer = ReportInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        review = Review.objects.filter(pk=review_id, status=Review.Status.PUBLISHED).first()
        if review is None:
            raise NotFound("Review was not found")
        item = call(
            report_review,
            review=review,
            user=request.user,
            **serializer.validated_data,
        )
        return Response({"id": str(item.id), "status": item.status}, status=status.HTTP_201_CREATED)


class ReviewAppealView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=ReviewAppealInputSerializer, responses={201: FreeFormOutputSerializer})
    def post(self, request: Request, review_id: Any) -> Response:
        serializer = ReviewAppealInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        review = Review.objects.filter(pk=review_id, user=request.user).first()
        if review is None:
            raise NotFound("Review was not found")
        item = call(appeal_review, review=review, user=request.user, **serializer.validated_data)
        return Response({"id": str(item.id), "status": item.status}, status=status.HTTP_201_CREATED)


class ReviewResponseView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=ReviewResponseInputSerializer, responses={201: FreeFormOutputSerializer})
    def post(self, request: Request, review_id: Any) -> Response:
        serializer = ReviewResponseInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        review = Review.objects.filter(pk=review_id, status=Review.Status.PUBLISHED).first()
        seller = Seller.objects.filter(pk=serializer.validated_data["seller_id"]).first()
        if review is None or seller is None:
            raise NotFound("Review or seller was not found")
        item = call(
            respond_to_review,
            review=review,
            user=request.user,
            seller=seller,
            body=serializer.validated_data["body"],
        )
        return Response({"id": str(item.id), "status": item.status}, status=status.HTTP_201_CREATED)


class ProductQuestionView(APIView):  # type: ignore[misc]
    def get_permissions(self) -> list[Any]:
        return [AllowAny()] if self.request.method == "GET" else [IsAuthenticated()]

    @extend_schema(operation_id="engagement_questions_list", responses=FreeFormOutputSerializer)
    def get(self, request: Request, product_slug: str) -> Response:
        product = Product.objects.filter(
            slug=product_slug, published_revision__isnull=False
        ).first()
        if product is None:
            raise NotFound("Product was not found")
        items = ProductQuestion.objects.filter(
            product=product, status="published"
        ).prefetch_related("answers")
        return Response({"results": [question_payload(item) for item in items[:100]]})

    @extend_schema(
        operation_id="engagement_questions_create",
        request=QuestionInputSerializer,
        responses={201: FreeFormOutputSerializer},
    )
    def post(self, request: Request, product_slug: str) -> Response:
        serializer = QuestionInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        product = Product.objects.filter(slug=product_slug).first()
        if product is None:
            raise NotFound("Product was not found")
        item = call(
            submit_question, product=product, user=request.user, **serializer.validated_data
        )
        return Response({"id": str(item.id), "status": item.status}, status=status.HTTP_201_CREATED)


class QuestionAnswerView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=AnswerInputSerializer, responses={201: FreeFormOutputSerializer})
    def post(self, request: Request, question_id: Any) -> Response:
        serializer = AnswerInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        question = ProductQuestion.objects.filter(pk=question_id).first()
        if question is None:
            raise NotFound("Question was not found")
        seller = Seller.objects.filter(pk=serializer.validated_data.get("seller_id")).first()
        item = call(
            submit_answer,
            question=question,
            user=request.user,
            identity_label=serializer.validated_data["identity_label"],
            body=serializer.validated_data["body"],
            seller=seller,
            citations=serializer.validated_data.get("citations", []),
        )
        return Response({"id": str(item.id), "status": item.status}, status=status.HTTP_201_CREATED)


class ProductVisualOptionsView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(responses={200: FreeFormOutputSerializer})
    def get(self, request: Request, product_slug: str) -> Response:
        product = Product.objects.filter(
            slug=product_slug, published_revision__isnull=False
        ).first()
        if product is None:
            raise NotFound("Product was not found")
        calibrations = (
            VisualCalibration.objects.filter(
                sku__product=product,
                status="validated",
                validated_at__isnull=False,
            )
            .filter(Q(expires_at__isnull=True) | Q(expires_at__gt=timezone.now()))
            .select_related("sku")
            .order_by("mode", "sku__name")
        )
        return Response(
            {
                "results": [
                    {
                        "sku_id": str(item.sku_id),
                        "sku_name": item.sku.name,
                        "mode": item.mode,
                        "source_reference": item.source_reference,
                        "license_reference": item.license_reference,
                        "validated_at": item.validated_at,
                        "expires_at": item.expires_at,
                    }
                    for item in calibrations
                ],
                "processing_default": "on_device",
                "beautification_enabled": False,
                "disclaimer": (
                    "نتیجه تخمینی است و نور، نمایشگر و فرمول واقعی می‌تواند رنگ را تغییر دهد."
                ),
                "camera_alternative": "انتخاب دستی رنگ و SKU همیشه در دسترس است.",
            }
        )


class VisualSessionView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=VisualSessionInputSerializer, responses={201: FreeFormOutputSerializer})
    def post(self, request: Request) -> Response:
        serializer = VisualSessionInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = call(create_visual_session, user=request.user, **serializer.validated_data)
        return Response(
            {
                "id": str(item.id),
                "mode": item.mode,
                "processing_mode": item.processing_mode,
                "raw_asset_retained": item.raw_asset_retained,
                "beautification_enabled": item.beautification_enabled,
                "expires_at": item.expires_at,
            },
            status=status.HTTP_201_CREATED,
        )


class VisualSessionDetailView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=None, responses={204: None})
    def delete(self, request: Request, session_id: Any) -> Response:
        session = VisualSession.objects.filter(pk=session_id, user=request.user).first()
        if session is None:
            raise NotFound("Visual session was not found")
        call(delete_visual_session, session=session, user=request.user)
        return Response(status=status.HTTP_204_NO_CONTENT)


class VisualMatchView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=VisualMatchInputSerializer, responses={201: FreeFormOutputSerializer})
    def post(self, request: Request, session_id: Any) -> Response:
        serializer = VisualMatchInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        session = VisualSession.objects.filter(pk=session_id, user=request.user).first()
        sku = SKU.objects.filter(pk=serializer.validated_data["sku_id"]).first()
        if session is None or sku is None:
            raise NotFound("Visual session or SKU was not found")
        item = call(
            add_visual_match,
            session=session,
            sku=sku,
            confidence=serializer.validated_data["confidence"],
            evidence=serializer.validated_data.get("evidence", {}),
        )
        return Response(
            {
                "id": str(item.id),
                "sku_id": str(item.sku_id),
                "confidence": item.confidence,
                "disclaimer": item.disclaimer,
            },
            status=status.HTTP_201_CREATED,
        )


class SavedLookView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=SavedLookInputSerializer, responses={201: FreeFormOutputSerializer})
    def post(self, request: Request, session_id: Any) -> Response:
        serializer = SavedLookInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        session = VisualSession.objects.filter(pk=session_id, user=request.user).first()
        sku = SKU.objects.filter(pk=serializer.validated_data["sku_id"]).first()
        if session is None or sku is None:
            raise NotFound("Visual session or SKU was not found")
        item = call(
            save_visual_look,
            session=session,
            user=request.user,
            sku=sku,
            title=serializer.validated_data["title"],
        )
        return Response({"id": str(item.id), "visibility": item.visibility}, status=201)


class CareReminderView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(operation_id="engagement_reminders_list", responses=FreeFormOutputSerializer)
    def get(self, request: Request) -> Response:
        return Response(
            {
                "results": list(
                    CareReminder.objects.filter(user=request.user).values(
                        "id", "kind", "schedule", "channel", "active", "next_run_at"
                    )[:100]
                )
            }
        )

    @extend_schema(
        operation_id="engagement_reminders_create",
        request=CareReminderInputSerializer,
        responses={201: FreeFormOutputSerializer},
    )
    def post(self, request: Request) -> Response:
        serializer = CareReminderInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        routine = Routine.objects.filter(pk=data.get("routine_id"), user=request.user).first()
        sku = SKU.objects.filter(pk=data.get("sku_id")).first()
        item = call(
            create_care_reminder,
            user=request.user,
            consent_id=data["consent_id"],
            kind=data["kind"],
            schedule=data["schedule"],
            channel=data["channel"],
            routine=routine,
            sku=sku,
        )
        return Response({"id": str(item.id), "active": item.active}, status=201)


class CareReminderStopView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=None, responses=FreeFormOutputSerializer)
    def post(self, request: Request, reminder_id: Any) -> Response:
        item = CareReminder.objects.filter(pk=reminder_id, user=request.user).first()
        if item is None:
            raise NotFound("Reminder was not found")
        item = call(stop_care_reminder, reminder=item, user=request.user)
        return Response({"id": str(item.id), "active": item.active})


class ExperienceView(APIView):  # type: ignore[misc]
    permission_classes = (IsAuthenticated,)

    @extend_schema(request=ExperienceInputSerializer, responses={201: FreeFormOutputSerializer})
    def post(self, request: Request) -> Response:
        serializer = ExperienceInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        sku = SKU.objects.filter(pk=data["sku_id"]).first()
        if sku is None:
            raise NotFound("SKU was not found")
        order_line = OrderLine.objects.filter(pk=data.get("order_line_id")).first()
        routine = Routine.objects.filter(pk=data.get("routine_id"), user=request.user).first()
        item = call(
            log_product_experience,
            user=request.user,
            sku=sku,
            consent_id=data["consent_id"],
            kind=data["kind"],
            severity=data["severity"],
            notes=data["notes"],
            order_line=order_line,
            routine=routine,
        )
        return Response(
            {"id": str(item.id), "safety_case_id": item.safety_case_id},
            status=status.HTTP_201_CREATED,
        )


class FeedbackView(APIView):  # type: ignore[misc]
    permission_classes = (AllowAny,)

    @extend_schema(request=FeedbackInputSerializer, responses={201: FreeFormOutputSerializer})
    def post(self, request: Request) -> Response:
        serializer = FeedbackInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = request.user if request.user.is_authenticated else None
        item = call(submit_feedback, user=user, **serializer.validated_data)
        return Response(
            {"public_number": item.public_number, "status": item.status},
            status=status.HTTP_201_CREATED,
        )


class ConsoleUGCQueueView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("support:operate", "catalog:publish")

    @extend_schema(responses=FreeFormOutputSerializer)
    def get(self, request: Request) -> Response:
        items = Review.objects.exclude(status=Review.Status.PUBLISHED).prefetch_related(
            "reports", "appeals", "responses"
        )
        return Response({"results": [review_payload(item, internal=True) for item in items[:100]]})


class ConsoleReviewModerationView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("support:operate", "catalog:publish")

    @extend_schema(request=ModerationInputSerializer, responses=FreeFormOutputSerializer)
    def post(self, request: Request, review_id: Any) -> Response:
        serializer = ModerationInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        review = Review.objects.filter(pk=review_id).first()
        if review is None:
            raise NotFound("Review was not found")
        item = call(moderate_review, review=review, actor=request.user, **serializer.validated_data)
        return Response(review_payload(item, internal=True))


class ConsoleVOCQueueView(APIView):  # type: ignore[misc]
    permission_classes = (HasAnyOperationPermission,)
    required_permissions = ("analytics:read", "support:operate")

    @extend_schema(responses=FreeFormOutputSerializer)
    def get(self, request: Request) -> Response:
        return Response(
            {
                "results": list(
                    FeedbackCase.objects.values(
                        "id",
                        "public_number",
                        "source",
                        "category",
                        "body_redacted",
                        "severity",
                        "segment",
                        "frequency",
                        "status",
                        "duplicate_of_id",
                        "review_due_at",
                    )[:100]
                )
            }
        )
