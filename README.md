# contractor

Define **data contracts** as Pydantic v2 models and validate CSV, JSON and YAML files against them, with readable error reports and JSON Schema export.

## Why
Bad data breaks pipelines quietly. contractor makes the shape of your data explicit, so problems show up at the boundary with an exact row, field and reason.

## Quick look (CLI planned, not built yet)
    contractor validate orders.csv --contract Order
    contractor validate events.json --contract Event --strict
    contractor schema Order > order.schema.json

## Pydantic features showcased
- Reusable Annotated types, plus field and model validators
- A custom type built with __get_pydantic_core_schema__
- Discriminated unions and generic models
- TypeAdapter, with strict vs lax mode
- Structured ValidationError reports
- JSON Schema generation
- A benchmark against dataclasses and marshmallow

## Usage (library)
    from pathlib import Path
    from contractor.contracts import Order
    from contractor.engine import validate_rows
    from contractor.loaders import load_file

    valid, errors = validate_rows(load_file(Path("examples/orders.csv")), Order)

`validate_rows` returns the valid models plus `(row_number, error_details)` for each bad row. `Order` has `id`, `email` (lowercased), `quantity` (> 0), `status` and `total` (a `Money` amount, so `"$1,250.00"` becomes `1250.00`).

## Development
    uv run pytest -v
    uv run ruff check
    uv run mypy src

## Roadmap
- [x] Project setup (uv, pytest, ruff, mypy)
- [x] Loaders and first contract
- [x] Custom types and validators (`fields.py`, `Money` in `money.py`)
- [ ] Unions and generics
- [ ] Strict mode
- [ ] Error reports
- [ ] CLI and schema export
- [ ] Benchmarks and CI

## Background
Built on the lessons in Pydantic Practice (link your lessons repo here).
