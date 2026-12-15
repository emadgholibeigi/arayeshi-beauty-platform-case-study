from rest_framework import serializers


class ProductReviewInputSerializer(serializers.Serializer):  # type: ignore[misc]
    sku_id = serializers.UUIDField(required=False, allow_null=True)
    order_line_id = serializers.UUIDField(required=False, allow_null=True)
    rating = serializers.IntegerField(min_value=1, max_value=5)
    dimensions = serializers.DictField(required=False)
    body = serializers.CharField(min_length=3, max_length=5000)
    usage_days = serializers.IntegerField(min_value=0, max_value=3650, default=0)
    self_reported_context = serializers.DictField(required=False)


class ModerationInputSerializer(serializers.Serializer):  # type: ignore[misc]
    action = serializers.ChoiceField(choices=("publish", "reject", "hide", "restore"))
    reason_codes = serializers.ListField(child=serializers.CharField(max_length=80), min_length=1)
    note = serializers.CharField(max_length=500)


class VoteInputSerializer(serializers.Serializer):  # type: ignore[misc]
    helpful = serializers.BooleanField()
    device_fingerprint = serializers.CharField(max_length=300, required=False, allow_blank=True)


class ReportInputSerializer(serializers.Serializer):  # type: ignore[misc]
    reason_code = serializers.ChoiceField(
        choices=("abuse", "pii", "advertising", "medical_claim", "illegal", "fake")
    )
    details = serializers.CharField(max_length=500, required=False, allow_blank=True)


class ReviewAppealInputSerializer(serializers.Serializer):  # type: ignore[misc]
    reason = serializers.CharField(min_length=3, max_length=1000)


class ReviewResponseInputSerializer(serializers.Serializer):  # type: ignore[misc]
    seller_id = serializers.UUIDField()
    body = serializers.CharField(min_length=3, max_length=2000)


class QuestionInputSerializer(serializers.Serializer):  # type: ignore[misc]
    body = serializers.CharField(min_length=3, max_length=2000)


class AnswerInputSerializer(serializers.Serializer):  # type: ignore[misc]
    identity_label = serializers.ChoiceField(choices=("customer", "seller", "expert"))
    seller_id = serializers.UUIDField(required=False, allow_null=True)
    body = serializers.CharField(min_length=3, max_length=3000)
    citations = serializers.ListField(child=serializers.DictField(), required=False)


class VisualSessionInputSerializer(serializers.Serializer):  # type: ignore[misc]
    mode = serializers.ChoiceField(
        choices=("try_on", "shade_match", "barcode", "ocr", "visual_search", "skin_guidance")
    )
    processing_mode = serializers.ChoiceField(choices=("on_device", "cloud"), default="on_device")
    consent_id = serializers.UUIDField(required=False, allow_null=True)
    retain_asset = serializers.BooleanField(default=False)


class VisualMatchInputSerializer(serializers.Serializer):  # type: ignore[misc]
    sku_id = serializers.UUIDField()
    confidence = serializers.DecimalField(max_digits=5, decimal_places=4, min_value=0, max_value=1)
    evidence = serializers.DictField(required=False)


class SavedLookInputSerializer(serializers.Serializer):  # type: ignore[misc]
    sku_id = serializers.UUIDField()
    title = serializers.CharField(min_length=1, max_length=120)


class CareReminderInputSerializer(serializers.Serializer):  # type: ignore[misc]
    consent_id = serializers.UUIDField()
    kind = serializers.ChoiceField(choices=("morning", "evening", "replenishment", "patch_test"))
    schedule = serializers.DictField()
    channel = serializers.ChoiceField(choices=("in_app", "push", "email", "sms"))
    routine_id = serializers.UUIDField(required=False, allow_null=True)
    sku_id = serializers.UUIDField(required=False, allow_null=True)


class ExperienceInputSerializer(serializers.Serializer):  # type: ignore[misc]
    sku_id = serializers.UUIDField()
    order_line_id = serializers.UUIDField(required=False, allow_null=True)
    routine_id = serializers.UUIDField(required=False, allow_null=True)
    consent_id = serializers.UUIDField()
    kind = serializers.ChoiceField(
        choices=("progress", "adverse_reaction", "safety_concern", "packaging_damage")
    )
    severity = serializers.ChoiceField(choices=("low", "normal", "high", "critical"))
    notes = serializers.CharField(min_length=3, max_length=5000)


class FeedbackInputSerializer(serializers.Serializer):  # type: ignore[misc]
    source = serializers.ChoiceField(
        choices=("in_product", "support", "review", "search", "return", "consultation", "sourcing")
    )
    category = serializers.CharField(max_length=60)
    body = serializers.CharField(min_length=3, max_length=5000)
    severity = serializers.ChoiceField(choices=("low", "normal", "high", "critical"))
    segment = serializers.CharField(max_length=60, required=False, allow_blank=True)


class FreeFormOutputSerializer(serializers.Serializer):  # type: ignore[misc]
    """Free-form response object; endpoint-specific input remains fully typed."""
