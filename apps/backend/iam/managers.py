from typing import TYPE_CHECKING, Any

from django.contrib.auth.base_user import BaseUserManager

from core.crypto import encrypt_text

if TYPE_CHECKING:
    from .models import User


class UserManager(BaseUserManager["User"]):
    use_in_migrations = True

    def create_user(
        self,
        email: str | None = None,
        password: str | None = None,
        *,
        phone_e164: str | None = None,
        **extra_fields: Any,
    ) -> "User":
        normalized_email = self.normalize_email(email) if email else None
        normalized_phone = phone_e164 or None
        if not normalized_email and not normalized_phone:
            raise ValueError("An email or phone number is required")
        from .models import Identity

        if (
            normalized_email
            and Identity.objects.filter(
                kind=Identity.Kind.EMAIL,
                value_hash=Identity.lookup_hash(Identity.Kind.EMAIL, normalized_email),
            ).exists()
        ):
            raise ValueError("An account already owns this identity")
        if (
            normalized_phone
            and Identity.objects.filter(
                kind=Identity.Kind.PHONE,
                value_hash=Identity.lookup_hash(Identity.Kind.PHONE, normalized_phone),
            ).exists()
        ):
            raise ValueError("An account already owns this identity")
        user = self.model(
            email=encrypt_text(normalized_email) if normalized_email else None,
            phone_e164=encrypt_text(normalized_phone) if normalized_phone else None,
            **extra_fields,
        )
        user.set_password(password)
        user.save(using=self._db)
        if normalized_email:
            Identity.create_verified(
                user=user, kind=Identity.Kind.EMAIL, value=normalized_email, primary=True
            )
        if normalized_phone:
            Identity.create_verified(
                user=user,
                kind=Identity.Kind.PHONE,
                value=normalized_phone,
                primary=not normalized_email,
            )
        return user

    def create_superuser(
        self, email: str, password: str | None = None, **extra_fields: Any
    ) -> "User":
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)
        if extra_fields.get("is_staff") is not True or extra_fields.get("is_superuser") is not True:
            raise ValueError("A superuser must have is_staff=True and is_superuser=True")
        return self.create_user(email=email, password=password, **extra_fields)
