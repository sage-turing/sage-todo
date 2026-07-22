import unittest
from unittest.mock import Mock

from fastapi_users import exceptions
from pydantic import ValidationError

from app.schemas.user import PASSWORD_TOO_LONG_MESSAGE, UserCreate
from app.users.manager import UserManager


class TestUserPasswordValidation(unittest.IsolatedAsyncioTestCase):
    def test_user_create_rejects_passwords_longer_than_72_bytes(self):
        with self.assertRaises(ValidationError) as exc_info:
            UserCreate(email='long@example.com', password='😀' * 19)

        self.assertIn(PASSWORD_TOO_LONG_MESSAGE, str(exc_info.exception))

    async def test_user_manager_rejects_passwords_longer_than_72_bytes(self):
        user_manager = UserManager(Mock())

        with self.assertRaises(exceptions.InvalidPasswordException) as exc_info:
            await user_manager.validate_password('😀' * 19, object())

        self.assertEqual(exc_info.exception.reason, PASSWORD_TOO_LONG_MESSAGE)

    async def test_user_manager_allows_passwords_up_to_72_bytes(self):
        user_manager = UserManager(Mock())

        await user_manager.validate_password('a' * 72, object())