from pathlib import Path

import pytest

from contractor.loaders import load_file


@pytest.mark.parametrize(
    ("name", "text"),
    [
        ("rows.csv", "id,status\n1,paid\n"),
        ("rows.json", '[{"id": "1", "status": "paid"}]'),
        ("rows.yaml", '- id: "1"\n  status: paid\n'),
    ],
)
def test_byte_order_mark_is_ignored(tmp_path: Path, name: str, text: str) -> None:
    path = tmp_path / name
    path.write_text(text, encoding="utf-8-sig")  # Excel and Notepad can add a BOM

    assert load_file(path) == [{"id": "1", "status": "paid"}]
