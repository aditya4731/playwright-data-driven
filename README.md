# playwright-data-driven

[![tests](https://github.com/aditya4731/playwright-data-driven/actions/workflows/tests.yml/badge.svg)](https://github.com/aditya4731/playwright-data-driven/actions) ![License: MIT](https://img.shields.io/badge/license-MIT-blue)

Data-driven UI tests with Python, pytest and Playwright. Test inputs live in CSV, JSON and Excel files under `testdata/`, and one loader turns any of them into `pytest.mark.parametrize` cases.

Targets: [saucedemo.com](https://www.saucedemo.com) and [the-internet.herokuapp.com](https://the-internet.herokuapp.com). All data is synthetic or the sites' public demo credentials.

## Layout

```
testdata/
  saucedemo_login.csv        5 login variants (valid, locked out, bad password, empty fields)
  saucedemo_checkout.xlsx    3 checkout form variants
  herokuapp_login.json       3 login variants
  herokuapp_inputs.xlsx      3 number-input values
  make_xlsx.py               regenerates the .xlsx files
utils/data_loader.py         load_rows() and params(): CSV / JSON / XLSX -> list of dicts / pytest.param
tests/test_saucedemo.py      login (CSV) and checkout (Excel)
tests/test_herokuapp.py      login (JSON) and number input (Excel)
```

## How it works

```python
from utils.data_loader import params

@pytest.mark.parametrize("row", params("saucedemo_login.csv"))
def test_login_csv(page, row): ...
```

`params()` picks the parser by file extension and uses the `case` column as the test id, so output reads `test_login_csv[locked_out]`. Adding a case means adding a row; no code changes.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
```

## Run

```powershell
pytest                    # all 14 cases, headless chromium
pytest -m saucedemo       # one site
pytest --headed           # watch the browser
pytest -k locked_out      # a single data row
```

Tests need internet access to the two public demo sites.

## Notes

- Excel values are read as strings so every loader returns the same shape.
- Empty cells become empty strings, which drives the "required field" cases.
