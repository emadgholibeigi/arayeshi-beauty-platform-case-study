from rest_framework import serializers

from ..models import QuarantinedUpload


class UploadCreateSerializer(serializers.Serializer):  # type: ignore[misc]
    purpose = serializers.ChoiceField(
        choices=["avatar", "identity_document", "seller_document", "support_attachment"]
    )
    file = serializers.FileField()


class UploadSerializer(serializers.ModelSerializer):  # type: ignore[misc]
    class Meta:
        model = QuarantinedUpload
        fields = (
            "id",
            "purpose",
            "original_name",
            "declared_content_type",
            "detected_content_type",
            "size_bytes",
            "sha256",
            "status",
            "rejection_reason",
            "created_at",
            "scanned_at",
        )
