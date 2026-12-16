import csv
import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import yaml

Row = dict[str, Any]

def load_csv(path: Path) -> list[Row]:
    """Read a CSV file into a list of row dicts (all values are strings)."""
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))
    
def load_json(path: Path) -> list[Row]:
    """Read a JSON file whose top level is a list of objects."""
    with path.open(encoding="utf-8-sig") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise TypeError(f"{path}: expected a list of rows at the top level")
    return data

def load_yaml(path: Path) -> list[Row]:
    """Read a YAML file whose top level is a list of mappings."""
    with path.open(encoding="utf-8") as f:
        data = yaml.safe_load(f)
    if not isinstance(data, list):
        raise TypeError(f"{path}: expected a list of rows at the top level")
    return data

_LOADERS: dict[str, Callable[[Path], list[Row]]] = {
    ".csv": load_csv,
    ".json": load_json,
    ".yaml": load_yaml,
    ".yml": load_yaml,
}

def load_file(path: Path) -> list[Row]:
    """Pick a loader from the file extension and use it."""
    loader = _LOADERS.get(path.suffix.lower())
    if loader is None:
        supported = ", ".join(sorted(_LOADERS))
        raise ValueError(f"Unsupported file type '{path.suffix}'. Use one of: {supported}")
    return loader(path)