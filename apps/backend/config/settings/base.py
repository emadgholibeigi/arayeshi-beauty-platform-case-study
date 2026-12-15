import os
from pathlib import Path

import dj_database_url
from corsheaders.defaults import default_headers

BASE_DIR = Path(__file__).resolve().parents[2]


def env_list(name: str, default: str = "") -> list[str]:
    return [item.strip() for item in os.getenv(name, default).split(",") if item.strip()]


SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "unsafe-local-phase-zero-key")
DEBUG = False
ALLOWED_HOSTS = env_list("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1,testserver")

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "corsheaders",
    "rest_framework",
    "drf_spectacular",
    "core",
    "iam",
    "notifications",
    "uploads",
    "catalog",
    "discovery",
    "marketplace",
    "commerce",
    "operations",
    "engagement",
]

MIDDLEWARE = [
    "core.middleware.CorrelationIdMiddleware",
    "core.middleware.SecurityHeadersMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    }
]
WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

DATABASES = {
    "default": dj_database_url.config(
        default=f"sqlite:///{BASE_DIR / 'db.sqlite3'}",
        conn_max_age=60,
        conn_health_checks=True,
    )
}

redis_url = os.getenv("REDIS_URL", "")
CACHES = (
    {"default": {"BACKEND": "django.core.cache.backends.redis.RedisCache", "LOCATION": redis_url}}
    if redis_url
    else {"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"}}
)

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

AUTH_USER_MODEL = "iam.User"
AUTHENTICATION_BACKENDS = ["iam.authentication.IdentityPasswordBackend"]
LANGUAGE_CODE = "fa"
LANGUAGES = [("fa", "فارسی"), ("en", "English")]
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

CORS_ALLOWED_ORIGINS = env_list(
    "CORS_ALLOWED_ORIGINS",
    (
        "http://localhost:3000,http://localhost:3001,"
        "http://127.0.0.1:3000,http://127.0.0.1:3001"
    ),
)

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": ["iam.authentication.OpaqueTokenAuthentication"],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticated"],
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    "DEFAULT_VERSIONING_CLASS": "rest_framework.versioning.NamespaceVersioning",
    "DEFAULT_VERSION": "v1",
    "ALLOWED_VERSIONS": ["v1"],
    "EXCEPTION_HANDLER": "core.api.exceptions.problem_details_handler",
    "DEFAULT_THROTTLE_RATES": {
        "otp_request": "5/minute",
        "otp_verify": "10/minute",
        "auth": "30/minute",
        "upload": "10/hour",
        "operations_mutation": "30/hour",
        "assistant": "30/minute",
        "analytics": "120/minute",
        "carrier_webhook": "600/minute",
    },
}

CORS_ALLOW_CREDENTIALS = True
CORS_ALLOW_HEADERS = (*default_headers, "idempotency-key", "x-assistant-session", "x-cart-token")
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"
CSRF_COOKIE_SAMESITE = "Lax"
AUTH_COOKIE_SECURE = os.getenv("AUTH_COOKIE_SECURE", "false").lower() == "true"
AUTH_ACCESS_TTL_SECONDS = int(os.getenv("AUTH_ACCESS_TTL_SECONDS", "900"))
AUTH_REFRESH_TTL_SECONDS = int(os.getenv("AUTH_REFRESH_TTL_SECONDS", "2592000"))
OTP_TTL_SECONDS = int(os.getenv("OTP_TTL_SECONDS", "300"))
OTP_MAX_ATTEMPTS = int(os.getenv("OTP_MAX_ATTEMPTS", "5"))
OTP_SANDBOX_CODE = os.getenv("OTP_SANDBOX_CODE", "123456")
PII_ENCRYPTION_KEY = os.getenv("PII_ENCRYPTION_KEY", "")
MAX_QUARANTINE_UPLOAD_BYTES = int(os.getenv("MAX_QUARANTINE_UPLOAD_BYTES", "10485760"))
NOTIFICATION_PROVIDER = os.getenv("NOTIFICATION_PROVIDER", "sandbox")
ALLOW_SYNTHETIC_CATALOG_DEMO = False
OPENSEARCH_URL = os.getenv("OPENSEARCH_URL", "")
SEARCH_INDEX_ALIAS = os.getenv("SEARCH_INDEX_ALIAS", "arayeshi-products")
SEARCH_REQUEST_TIMEOUT_SECONDS = float(os.getenv("SEARCH_REQUEST_TIMEOUT_SECONDS", "0.35"))
SEARCH_EVENT_RETENTION_DAYS = int(os.getenv("SEARCH_EVENT_RETENTION_DAYS", "90"))
SEARCH_GAP_SLA_HOURS = int(os.getenv("SEARCH_GAP_SLA_HOURS", "72"))
VISUAL_SEARCH_MAX_BYTES = int(os.getenv("VISUAL_SEARCH_MAX_BYTES", str(5 * 1024 * 1024)))
VISUAL_SEARCH_MAX_PIXELS = int(os.getenv("VISUAL_SEARCH_MAX_PIXELS", str(16_000_000)))
OFFER_SOURCE_FRESHNESS_HOURS = int(os.getenv("OFFER_SOURCE_FRESHNESS_HOURS", "168"))
OFFER_PRICE_FRESHNESS_HOURS = int(os.getenv("OFFER_PRICE_FRESHNESS_HOURS", "24"))
INVENTORY_FRESHNESS_HOURS = int(os.getenv("INVENTORY_FRESHNESS_HOURS", "24"))
SELLER_REVALIDATION_DAYS = int(os.getenv("SELLER_REVALIDATION_DAYS", "365"))
MARKETPLACE_GAP_SLA_HOURS = int(os.getenv("MARKETPLACE_GAP_SLA_HOURS", "72"))
SELLER_CONTRACT_VERSION = os.getenv("SELLER_CONTRACT_VERSION", "v2026.1")
SELLER_CONTRACT_SHA256 = os.getenv(
    "SELLER_CONTRACT_SHA256",
    "6a61f768490e02b62198f903aca6fd96a4bbaf9a1c0af3c330a8b682bbdcf197",
)
CART_TTL_DAYS = int(os.getenv("CART_TTL_DAYS", "30"))
CHECKOUT_RESERVATION_MINUTES = int(os.getenv("CHECKOUT_RESERVATION_MINUTES", "15"))
ALLOW_SANDBOX_PAYMENT = False
SANDBOX_PAYMENT_SECRET = os.getenv(
    "SANDBOX_PAYMENT_SECRET", "unsafe-local-phase-five-payment-secret"
)
ZARINPAL_MERCHANT_ID = os.getenv("ZARINPAL_MERCHANT_ID", "")
ZARINPAL_CALLBACK_URL = os.getenv("ZARINPAL_CALLBACK_URL", "")
ZARINPAL_REQUEST_URL = os.getenv(
    "ZARINPAL_REQUEST_URL", "https://api.zarinpal.com/pg/v4/payment/request.json"
)
ZARINPAL_VERIFY_URL = os.getenv(
    "ZARINPAL_VERIFY_URL", "https://api.zarinpal.com/pg/v4/payment/verify.json"
)
ZARINPAL_GATEWAY_URL = os.getenv(
    "ZARINPAL_GATEWAY_URL", "https://www.zarinpal.com/pg/StartPay/"
)
KAVENEGAR_API_KEY = os.getenv("KAVENEGAR_API_KEY", "")
KAVENEGAR_SENDER = os.getenv("KAVENEGAR_SENDER", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
SELF_HOSTED_AI_BASE_URL = os.getenv("SELF_HOSTED_AI_BASE_URL", "")
SELF_HOSTED_AI_ENABLED = os.getenv("SELF_HOSTED_AI_ENABLED", "false").lower() == "true"
SELF_HOSTED_AI_MODEL = os.getenv("SELF_HOSTED_AI_MODEL", "gemma3:4b-it")
SELF_HOSTED_AI_TIMEOUT_SECONDS = float(os.getenv("SELF_HOSTED_AI_TIMEOUT_SECONDS", "45"))
CHECKOUT_TERMS_VERSION = os.getenv("CHECKOUT_TERMS_VERSION", "v2026.1")
CHECKOUT_TERMS_SHA256 = os.getenv(
    "CHECKOUT_TERMS_SHA256",
    "697ecccb2d3340290c3dd8fd4e4e75dc52e038664f177bd982f87568846350bb",
)
CHECKOUT_PRIVACY_VERSION = os.getenv("CHECKOUT_PRIVACY_VERSION", "v2026.1")
CHECKOUT_PRIVACY_SHA256 = os.getenv(
    "CHECKOUT_PRIVACY_SHA256",
    "8dcad8b25d77222f1794b950c5021bb21ce9ef5a3de0a44709f05ca5477305eb",
)
CHECKOUT_RETURN_POLICY_VERSION = os.getenv("CHECKOUT_RETURN_POLICY_VERSION", "v2026.1")
CHECKOUT_RETURN_POLICY_SHA256 = os.getenv(
    "CHECKOUT_RETURN_POLICY_SHA256",
    "76434bbc4f8a01e8136fd97e70ac6f1964359e1842b131fb208e367ad0b59af3",
)
OPERATIONS_HIGH_VALUE_MINOR = int(os.getenv("OPERATIONS_HIGH_VALUE_MINOR", "50000000"))
SANDBOX_CARRIER_SECRET = os.getenv(
    "SANDBOX_CARRIER_SECRET", "unsafe-local-phase-six-carrier-secret"
)
SUPPORT_DEFAULT_RESPONSE_MINUTES = int(os.getenv("SUPPORT_DEFAULT_RESPONSE_MINUTES", "60"))
SUPPORT_DEFAULT_RESOLUTION_HOURS = int(os.getenv("SUPPORT_DEFAULT_RESOLUTION_HOURS", "24"))
AI_ASSISTANT_ENABLED = os.getenv("AI_ASSISTANT_ENABLED", "true").lower() == "true"
AI_CONVERSATION_RETENTION_DAYS = int(os.getenv("AI_CONVERSATION_RETENTION_DAYS", "30"))
AI_PAID_PROVIDERS_ALLOWED = os.getenv("AI_PAID_PROVIDERS_ALLOWED", "false").lower() == "true"

SPECTACULAR_SETTINGS = {
    "TITLE": "Arayeshi API",
    "DESCRIPTION": "Contract-first API for the Arayeshi commerce and knowledge platform.",
    "VERSION": "0.1.0",
    "OAS_VERSION": "3.1.0",
    "SERVERS": [{"url": "/", "description": "Current API origin"}],
    "LICENSE": {
        "name": "Proprietary",
        "url": "https://arayeshi.example/legal/license",
    },
    "SERVE_INCLUDE_SCHEMA": False,
    "ENUM_NAME_OVERRIDES": {
        "SearchGapStatusEnum": "discovery.models.SearchGap.Status",
        "SellerVerificationStatusEnum": "marketplace.models.SellerDocument.Status",
        "SupportChannelEnum": ["in_app", "chat", "email", "phone", "telegram"],
        "ConsultationChannelEnum": ["chat", "voice", "video"],
        "MarketingChannelEnum": ["email", "sms", "push", "in_app"],
        "SupportSeverityEnum": ["low", "normal", "high", "urgent"],
        "DiscoverySeverityEnum": ["low", "medium", "high", "critical"],
        "EngagementSeverityEnum": ["low", "normal", "high", "critical"],
    },
}

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {"verbose": {"format": "{asctime} {levelname} {name} {message}", "style": "{"}},
    "handlers": {"console": {"class": "logging.StreamHandler", "formatter": "verbose"}},
    "root": {"handlers": ["console"], "level": os.getenv("LOG_LEVEL", "INFO")},
}
