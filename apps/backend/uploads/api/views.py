from django.db import IntegrityError
from drf_spectacular.utils import extend_schema
from rest_framework.exceptions import NotFound, ValidationError
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from core.services import audit, enqueue_event
from iam.throttles import UploadThrottle

from ..models import QuarantinedUpload
from ..services import inspect_upload
from .serializers import UploadCreateSerializer, UploadSerializer


class UploadListCreateView(APIView):  # type: ignore[misc]
    parser_classes = [MultiPartParser, FormParser]
    throttle_classes = [UploadThrottle]
    serializer_class = UploadCreateSerializer

    @extend_schema(operation_id="v1_uploads_list", responses=UploadSerializer(many=True))
    def get(self, request: Request) -> Response:
        return Response(
            UploadSerializer(request.user.uploads.order_by("-created_at"), many=True).data
        )

    @extend_schema(request=UploadCreateSerializer, responses={201: UploadSerializer})
    def post(self, request: Request) -> Response:
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        file = serializer.validated_data["file"]
        declared = str(getattr(file, "content_type", ""))
        size, digest, detected = inspect_upload(file, declared)
        try:
            upload = QuarantinedUpload.objects.create(
                owner=request.user,
                purpose=serializer.validated_data["purpose"],
                file=file,
                original_name=str(file.name)[:240],
                declared_content_type=declared,
                detected_content_type=detected,
                size_bytes=size,
                sha256=digest,
            )
        except IntegrityError as exc:
            raise ValidationError(
                {"file": "This file is already quarantined for the same purpose"}
            ) from exc
        enqueue_event(
            event_type="upload.quarantined",
            aggregate_type="upload",
            aggregate_id=str(upload.id),
            deduplication_key=f"upload-quarantined:{upload.id}",
            payload={
                "owner_id": str(request.user.id),
                "purpose": upload.purpose,
                "sha256": upload.sha256,
            },
            correlation_id=request.correlation_id,
        )
        audit(
            actor=request.user,
            action="upload.quarantined",
            resource_type="upload",
            resource_id=str(upload.id),
            request=request,
        )
        return Response(UploadSerializer(upload).data, status=201)


class UploadDetailView(APIView):  # type: ignore[misc]
    serializer_class = UploadSerializer

    @extend_schema(operation_id="v1_uploads_retrieve", responses=UploadSerializer)
    def get(self, request: Request, upload_id: str) -> Response:
        upload = request.user.uploads.filter(pk=upload_id).first()
        if not upload:
            raise NotFound()
        return Response(UploadSerializer(upload).data)
