import pytest
from playwright.sync_api import Page, expect

from utils.data_loader import params

BASE = "https://the-internet.herokuapp.com"


@pytest.mark.herokuapp
@pytest.mark.parametrize("row", params("herokuapp_login.json"))
def test_login_json(page: Page, row):
    page.goto(f"{BASE}/login")
    page.fill("#username", row["username"])
    page.fill("#password", row["password"])
    page.click("button[type=submit]")
    expect(page.locator("#flash")).to_contain_text(row["expected"])


@pytest.mark.herokuapp
@pytest.mark.parametrize("row", params("herokuapp_inputs.xlsx"))
def test_number_input_xlsx(page: Page, row):
    page.goto(f"{BASE}/inputs")
    box = page.locator("input[type=number]")
    box.fill(row["value"])
    expect(box).to_have_value(row["expected"])
