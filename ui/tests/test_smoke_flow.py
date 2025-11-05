import os
import pytest
from playwright.sync_api import Page, expect
from ui.pages.home_page import HomePage
from ui.pages.pdp_page import PDPPage
from ui.pages.cart_page import CartPage

BASE_UI = os.getenv("BASE_UI", "http://localhost:3000")

@pytest.mark.smoke
def test_smoke_add_to_cart_and_checkout(page: Page):
    home = HomePage(page)
    home.goto(BASE_UI)
    home.search("phone")
    home.expect_results()

    # Переход на первую карточку товара
    page.locator("[data-testid='catalog-grid'] a").first.click()
    pdp = PDPPage(page)
    pdp.expect_price_visible()
    pdp.add_to_cart()

    cart = CartPage(page)
    cart.goto(BASE_UI)
    cart.expect_total()
    cart.proceed_to_checkout()
    # Проверка, что мы на странице checkout
    expect(page).to_have_url(lambda url: "/checkout" in url)
