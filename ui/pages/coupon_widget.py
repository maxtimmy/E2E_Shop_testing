from playwright.sync_api import Page, expect

class CouponWidget:
    def __init__(self, page: Page):
        self.page = page
        self.input = page.get_by_placeholder("Coupon code")
        self.apply_btn = page.get_by_role("button", name="Apply coupon")
        self.discount = page.locator("[data-testid='discount-amount']")

    def apply(self, code: str):
        self.input.fill(code)
        self.apply_btn.click()

    def expect_applied(self):
        expect(self.discount).to_be_visible()
