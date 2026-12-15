from django.test import TestCase

from .models import Identity, User


class UserManagerTests(TestCase):
    def test_create_user_with_email(self) -> None:
        user = User.objects.create_user(email="USER@example.com", password="safe-test-password")

        self.assertNotEqual(user.email, "USER@example.com")
        identity = user.identities.get(kind=Identity.Kind.EMAIL)
        self.assertEqual(identity.reveal(), "user@example.com")
        self.assertTrue(user.check_password("safe-test-password"))

    def test_identity_is_required(self) -> None:
        with self.assertRaisesMessage(ValueError, "email or phone"):
            User.objects.create_user()
