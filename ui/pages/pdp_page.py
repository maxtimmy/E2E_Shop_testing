from playwright.sync_api import Page, expect

class PDPPage:
    def __init__(self, page: Page):
        self.page = page
        self.add_to_cart_btn = page.get_by_role("button", name="Add to cart")
        self.price = page.locator("[data-testid='price']")

    def add_to_cart(self):
        self.add_to_cart_btn.click()

    def expect_price_visible(self):
        expect(self.price).to_be_visible()
