import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("http://127.0.0.1:8000/form")

        yield page

        browser.close()


def test_electronics_order(page):
    page.locator("#product").fill("Laptop")
    page.locator("#category").select_option("Electronics")
    page.locator("#quantity").fill("2")
    page.locator("#price").fill("50000")
    page.locator("button").click()

    result = page.locator("#result")
    result.wait_for(state="visible")

    assert '"total_amount": 118000' in result.inner_text()
    assert '"warehouse": "W2"' in result.inner_text()


def test_clothing_order(page):
    page.locator("#product").fill("Shirt")
    page.locator("#category").select_option("Clothing")
    page.locator("#quantity").fill("3")
    page.locator("#price").fill("1000")
    page.locator("button").click()

    result = page.locator("#result")
    result.wait_for(state="visible")

    assert '"tax_rate": 12' in result.inner_text()
    assert '"total_amount": 3360' in result.inner_text()


def test_groceries_order(page):
    page.locator("#product").fill("Rice")
    page.locator("#category").select_option("Groceries")
    page.locator("#quantity").fill("5")
    page.locator("#price").fill("100")
    page.locator("button").click()

    result = page.locator("#result")
    result.wait_for(state="visible")

    assert '"tax_rate": 5' in result.inner_text()
    assert '"total_amount": 525' in result.inner_text()



def test_invalid_quantity(page):
    page.locator("#product").fill("Toy")
    page.locator("#category").select_option("Electronics")
    page.locator("#quantity").fill("0")
    page.locator("#price").fill("100")

    # Check browser-side validation
    is_valid = page.locator("#quantity").evaluate(
        "(element) => element.checkValidity()"
    )

    assert is_valid is False

    print("Invalid quantity correctly rejected by browser!")

