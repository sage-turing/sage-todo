import uuid

from pydantic import EmailStr, validator
from fastapi_users import schemas

MAX_PASSWORD_BYTES = 72
PASSWORD_TOO_LONG_MESSAGE = (
    f"Password must not exceed {MAX_PASSWORD_BYTES} bytes. "
    "Please choose a shorter password."
)


def validate_password_length(password: str) -> str:
    if len(password.encode("utf-8")) > MAX_PASSWORD_BYTES:
        raise ValueError(PASSWORD_TOO_LONG_MESSAGE)
    return password


class UserRead(schemas.BaseUser[uuid.UUID]):
    email: EmailStr
    is_superuser: bool


class UserCreate(schemas.BaseUserCreate):
    email: EmailStr
    password: str

    @validator("password")
    def password_length(cls, v: str) -> str:
        return validate_password_length(v)


class UserUpdate(schemas.BaseUserUpdate):
    password: str

    @validator("password")
    def password_length(cls, v: str) -> str:
        return validate_password_length(v)
