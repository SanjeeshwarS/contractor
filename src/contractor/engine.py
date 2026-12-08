"""Validation engine: run raw rows through a contract."""

from typing import Any

from pydantic import BaseModel, TypeAdapter, ValidationError


def validate_rows[M: BaseModel](
    rows: list[dict[str, Any]], model: type[M]
) -> tuple[list[M], list[tuple[int, list[Any]]]]:
    """Validate each row against `model`.

    Returns (valid_models, errors). Each error is (row_number, details),
    where row_number starts at 1 and details is Pydantic's error list.
    """
    adapter = TypeAdapter(model)  # build once, reuse for every row
    valid: list[M] = []
    errors: list[tuple[int, list[Any]]] = []

    for index, row in enumerate(rows, start=1):
        try:
            valid.append(adapter.validate_python(row))
        except ValidationError as exc:
            errors.append((index, exc.errors()))

    return valid, errors
