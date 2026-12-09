"""Reusable annotated field types."""

from typing import Annotated, Any, Literal

from pydantic import AfterValidator, BeforeValidator, EmailStr, Field


def _clean_status(value: Any) -> Any:
    """Trim and lowercase strings, so ' Paid ' becomes 'paid'."""
    if isinstance(value, str):
        return value.strip().lower()
    return value


def _lowercase(value: str) -> str:
    return value.lower()


PositiveInt = Annotated[int, Field(gt=0)]

Status = Annotated[
    Literal["paid", "pending", "refunded"],
    BeforeValidator(_clean_status),
]

NormalizedEmail = Annotated[EmailStr, AfterValidator(_lowercase)]