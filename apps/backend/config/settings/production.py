from django.core.exceptions import ImproperlyConfigured

from .base import *  # noqa: F403

if SECRET_KEY == "unsafe-local-phase-zero-key":  # noqa: F405
    raise ImproperlyConfigured("DJANGO_SECRET_KEY must be configured in production")
if not ALLOWED_HOSTS:  # noqa: F405
    raise ImproperlyConfigured("DJANGO_ALLOWED_HOSTS must be configured in production")
if not PII_ENCRYPTION_KEY:  # noqa: F405
    raise ImproperlyConfigured("PII_ENCRYPTION_KEY must be configured in production")
if NOTIFICATION_PROVIDER in {"sandbox", "unconfigured"}:  # noqa: F405
    raise ImproperlyConfigured("A production NOTIFICATION_PROVIDER must be configured")

SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 31_536_000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = "DENY"
AUTH_COOKIE_SECURE = True
