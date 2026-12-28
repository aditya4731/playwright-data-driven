import pytest
from playwright.sync_api import Page, expect

from utils.data_loader import params

BASE = "https://www.saucedemo.com"


@pytest.mark.saucedemo
@pytest.mark.parametrize("row", params("saucedemo_login.csv"))
def test_login_csv(page: Page, row):
    page.goto(BASE)
    page.fill("#user-name", row["username"])
    page.fill("#password", row["password"])
    page.click("#login-button")
    if row["expected"] == "success":
        expect(page).to_have_url(f"{BASE}/inventory.html")
        expect(page.locator(".inventory_item").first).to_be_visible()
    else:
        expect(page.locator("[data-test=error]")).to_contain_text(row["expected"])


@pytest.mark.saucedemo
@pytest.mark.parametrize("row", params("saucedemo_checkout.xlsx"))
def test_checkout_xlsx(page: Page, row):
    page.goto(BASE)
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    page.click("[data-test=add-to-cart-sauce-labs-backpack]")
    page.click(".shopping_cart_link")
    page.click("[data-test=checkout]")
    page.fill("[data-test=firstName]", row["first"])
    page.fill("[data-test=lastName]", row["last"])
    page.fill("[data-test=postalCode]", row["zip"])
    page.click("[data-test=continue]")
    if row["expected"].startswith("Thank"):
        page.click("[data-test=finish]")
        expect(page.locator(".complete-header")).to_have_text(row["expected"])
    else:
        expect(page.locator("[data-test=error]")).to_contain_text(row["expected"])
