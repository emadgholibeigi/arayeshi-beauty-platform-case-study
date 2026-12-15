from .base import *  # noqa: F403

DEBUG = False
ALLOW_SYNTHETIC_CATALOG_DEMO = True
ALLOW_SANDBOX_PAYMENT = True
PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
