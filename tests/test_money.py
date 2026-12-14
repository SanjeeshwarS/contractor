from decimal import Decimal

import pytest
from pydantic import BaseModel, TypeAdapter, ValidationError

from contractor.money import Money

adapter = TypeAdapter(Money)


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("12.5", "12.50"),
        ("$1,200", "1200.00"),
        ("  $3.456  ", "3.46"),
        ("-5", "-5.00"),
        ("0", "0.00"),
        (12, "12.00"),
        (12.5, "12.50"),
        (Decimal(3), "3.00"),
        (Money(Decimal("1.00")), "1.00"),
    ],
)
def test_valid_inputs_become_two_decimal_money(raw, expected):
    assert adapter.validate_python(raw) == Money(Decimal(expected))


@pytest.mark.parametrize(
    ("raw", "error_type"),
    [
        ("abc", "money_parse"),
        ("nan", "money_parse"),
        ("inf", "money_parse"),
        ("", "money_parse"),
        (True, "money_type"),
        (None, "money_type"),
        ([], "money_type"),
    ],
)
def test_invalid_inputs_raise_custom_error(raw, error_type):
    with pytest.raises(ValidationError) as exc_info:
        adapter.validate_python(raw)
    assert exc_info.value.errors()[0]["type"] == error_type


def test_works_as_a_model_field_and_serializes_to_string():
    class Item(BaseModel):
        price: Money

    item = Item(price="$9.5")
    assert item.price == Money(Decimal("9.50"))
    assert item.model_dump() == {"price": "9.50"}
    assert item.model_dump_json() == '{"price":"9.50"}'


def test_json_schema_is_a_string_with_example():
    schema = adapter.json_schema()
    assert schema["type"] == "string"
    assert schema["examples"] == ["12.50"]

def test_equal_money_is_hashable_and_dedupes():
    a = Money(Decimal("1.00"))
    b = Money.parse("$1")
    assert hash(a) == hash(b)
    assert len({a, b}) == 1
