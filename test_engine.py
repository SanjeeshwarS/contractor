from pathlib import Path

import pytest

from contractor.contracts import Order
from contractor.engine import validate_rows
from contractor.loaders import load_file

EXAMPLES = Path(__file__).parent.parent / "examples"


@pytest.mark.parametrize("name", ["orders.csv", "orders.json", "orders.yaml"])
def test_example_files_have_three_valid_rows(name):
    valid, errors = validate_rows(load_file(EXAMPLES / name), Order)
    assert len(valid) == 3
    assert [row_number for row_number, _ in errors] == [3, 5]