# contractor

Define **data contracts** as Pydantic v2 models and validate CSV, JSON and YAML files against them, with readable error reports and JSON Schema export.

## Why
Bad data breaks pipelines quietly. contractor makes the shape of your data explicit, so problems show up at the boundary with an exact row, field and reason.

## Quick look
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

## Roadmap
- [ ] Project setup (uv, pytest, ruff, mypy)
- [ ] Loaders and first contract
- [ ] Custom types and validators
- [ ] Unions and generics
- [ ] Strict mode
- [ ] Error reports
- [ ] CLI and schema export
- [ ] Benchmarks and CI

## Background
Built on the lessons in Pydantic Practice (link your lessons repo here).
