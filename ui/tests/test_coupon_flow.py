import os
import pytest
from playwright.sync_api import expect
from ui.pages.home_page import HomePage
from ui.pages.pdp_page import PDPPage
from ui.pages.cart_page import CartPage
from ui.pages.coupon_widget import CouponWidget

BASE_UI = os.getenv("BASE_UI", "http://localhost:3000")

@pytest.mark.smoke
def test_apply_coupon_in_cart(page):
    home = HomePage(page)
    home.goto(BASE_UI)
    home.search("phone")
    home.expect_results()
    page.locator("[data-testid='catalog-grid'] a").first.click()
    pdp = PDPPage(page)
    pdp.add_to_cart()
    cart = CartPage(page)
    cart.goto(BASE_UI)
    cart.expect_total()
    coupon = CouponWidget(page)
    coupon.apply("SAVE10")
    coupon.expect_applied()
    # Проверяем, что total уменьшился визуально — упрощённо
    expect(page.locator("[data-testid='cart-total']")).to_be_visible()
