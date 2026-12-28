"""Load test data from CSV, JSON or XLSX into lists of dicts / pytest params."""
import csv
import json
from pathlib import Path

import pytest
from openpyxl import load_workbook

DATA_DIR = Path(__file__).resolve().parent.parent / "testdata"


def load_rows(filename):
    path = DATA_DIR / filename
    ext = path.suffix.lower()
    if ext == ".csv":
        with path.open(newline="", encoding="utf-8") as f:
            return [dict(r) for r in csv.DictReader(f)]
    if ext == ".json":
        return json.loads(path.read_text(encoding="utf-8"))
    if ext == ".xlsx":
        ws = load_workbook(path, read_only=True, data_only=True).active
        rows = list(ws.iter_rows(values_only=True))
        header = [str(h) for h in rows[0]]
        return [
            {h: ("" if v is None else str(v)) for h, v in zip(header, r)}
            for r in rows[1:]
        ]
    raise ValueError(f"Unsupported data file type: {ext}")


def params(filename, id_key="case"):
    """Return pytest.param list, using the id_key column as the test id."""
    return [pytest.param(r, id=r.get(id_key)) for r in load_rows(filename)]
