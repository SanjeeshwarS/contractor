"""A custom Pydantic type for money amounts."""

from decimal import Decimal, InvalidOperation
from typing import Any

from pydantic import GetCoreSchemaHandler, GetJsonSchemaHandler
from pydantic_core import PydanticCustomError, core_schema


class Money:
    """A money amount stored as a Decimal with 2 decimal places."""

    __slots__ = ("amount",)

    def __init__(self, amount: Decimal) -> None:
        self.amount = amount

    def __repr__(self) -> str:
        return f"Money({self.amount})"

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Money) and self.amount == other.amount

    def __hash__(self) -> int:
        return hash(self.amount)

    @classmethod
    def parse(cls, value: Any) -> "Money":
        if isinstance(value, Money):
            return value
        if isinstance(value, bool) or not isinstance(value, (int, float, Decimal, str)):
            raise PydanticCustomError("money_type", "Money must be a number or a string")
        if isinstance(value, str):
            text = value.strip().lstrip("$").replace(",", "")
        else:
            text = str(value)
        try:
            amount = Decimal(text)
            if not amount.is_finite():
                raise InvalidOperation
            amount = amount.quantize(Decimal("0.01"))
        except InvalidOperation:
            raise PydanticCustomError(
                "money_parse", "Cannot parse {value} as money", {"value": repr(value)}
            )
        return cls(amount)

    @classmethod
    def __get_pydantic_core_schema__(
        cls, source: Any, handler: GetCoreSchemaHandler
    ) -> core_schema.CoreSchema:
        return core_schema.no_info_plain_validator_function(
            cls.parse,
            serialization=core_schema.plain_serializer_function_ser_schema(
                lambda m: str(m.amount), return_schema=core_schema.str_schema()
            ),
        )

    @classmethod
    def __get_pydantic_json_schema__(
        cls, schema: core_schema.CoreSchema, handler: GetJsonSchemaHandler
    ) -> dict[str, Any]:
        return {"type": "string", "examples": ["12.50"], "description": "Money amount, 2 decimals"}