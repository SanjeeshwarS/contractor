# contractor

A data contract validator built on Pydantic v2. Define the shape of a dataset as a Pydantic model, load it from CSV, JSON or YAML, and get back the valid rows together with a precise report of every invalid one.

> **Status:** early development. The library API below works today. The command-line interface and JSON Schema export are planned (see [Roadmap](#roadmap)).

## Features

- Load rows from `.csv`, `.json`, `.yaml` and `.yml` files.
- Validate every row against a contract and collect all field errors per row, not just the first.
- Reusable annotated field types: `PositiveInt`, `NormalizedEmail` (lowercased), and `Status` (trimmed, case-insensitive).
- A custom `Money` type that accepts values such as `"$1,250.00"`, `42.5` or `Decimal("3")`, normalizes them to two decimal places, and serializes to a string.

## Requirements

- Python 3.12 or later
- [uv](https://docs.astral.sh/uv/)

## Installation

```bash
git clone https://github.com/SanjeeshwarS/contractor.git
cd contractor
uv sync
```

## Usage

```python
from pathlib import Path

from contractor.contracts import Order
from contractor.engine import validate_rows
from contractor.loaders import load_file

rows = load_file(Path("examples/orders.csv"))
valid, errors = validate_rows(rows, Order)

for row_number, details in errors:
    print(f"Row {row_number}: {[(e['loc'], e['msg']) for e in details]}")
```

`validate_rows` returns a tuple of:

- the list of valid model instances, and
- a list of `(row_number, error_details)` pairs, where row numbers start at 1 and `error_details` is Pydantic's standard error list.

### The `Order` contract

| Field      | Type              | Rule                                             |
|------------|-------------------|--------------------------------------------------|
| `id`       | `int`             | Required                                         |
| `email`    | `NormalizedEmail` | Valid email address, lowercased                  |
| `quantity` | `PositiveInt`     | Integer greater than 0                           |
| `status`   | `Status`          | One of `paid`, `pending`, `refunded`             |
| `total`    | `Money`           | Number or money string, rounded to 2 decimals    |

Contracts are ordinary Pydantic models, so you can define your own in the same way.

## Project layout

```
src/contractor/
    contracts.py   Data contracts (Pydantic models)
    fields.py      Reusable annotated field types
    money.py       Custom Money type
    loaders.py     CSV, JSON and YAML loaders
    engine.py      Row validation engine
examples/          Sample datasets in each supported format
tests/             Test suite
```

## Development

```bash
uv run pytest -v     # run the tests
uv run ruff check    # lint
uv run mypy src      # type-check
```

## Roadmap

- [x] Project setup (uv, pytest, ruff, mypy)
- [x] Loaders, contracts and validation engine
- [x] Reusable field types and the `Money` type
- [ ] Discriminated unions and a generic `Result[T]`
- [ ] Strict and lax validation modes
- [ ] Human-readable error reports
- [ ] Command-line interface and JSON Schema export
- [ ] Benchmarks and continuous integration
