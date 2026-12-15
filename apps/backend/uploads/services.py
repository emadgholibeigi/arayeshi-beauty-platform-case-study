from __future__ import annotations

import hashlib
from typing import BinaryIO

from django.conf import settings
from rest_framework.exceptions import ValidationError

ALLOWED_SIGNATURES = {
    b"\x89PNG\r\n\x1a\n": "image/png",
    b"\xff\xd8\xff": "image/jpeg",
    b"%PDF": "application/pdf",
}


def inspect_upload(file: BinaryIO, declared_type: str) -> tuple[int, str, str]:
    digest = hashlib.sha256()
    size = 0
    head = b""
    for chunk in iter(lambda: file.read(64 * 1024), b""):
        if not head:
            head = chunk[:16]
        size += len(chunk)
        if size > settings.MAX_QUARANTINE_UPLOAD_BYTES:
            raise ValidationError(
                {"file": "File exceeds quarantine size limit"}, code="upload_too_large"
            )
        digest.update(chunk)
    file.seek(0)
    detected = next(
        (mime for signature, mime in ALLOWED_SIGNATURES.items() if head.startswith(signature)), ""
    )
    if not detected or detected != declared_type:
        raise ValidationError(
            {"file": "File signature or content type is not allowed"}, code="upload_type_invalid"
        )
    return size, digest.hexdigest(), detected
