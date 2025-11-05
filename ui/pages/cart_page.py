from playwright.sync_api import Page, expect

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.total = page.locator("[data-testid='cart-total']")
        self.checkout_btn = page.get_by_role("button", name="Checkout")

    def goto(self, base_url: str):
        self.page.goto(f"{base_url}/cart")

    def proceed_to_checkout(self):
        self.checkout_btn.click()

    def expect_total(self):
        expect(self.total).to_be_visible()
