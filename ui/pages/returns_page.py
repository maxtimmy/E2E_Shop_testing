from playwright.sync_api import Page, expect

class ReturnsPage:
    def __init__(self, page: Page):
        self.page = page
        self.order_id_input = page.get_by_placeholder("Order ID")
        self.reason_select = page.locator("[data-testid='return-reason']")
        self.submit_btn = page.get_by_role("button", name="Request return")
        self.toast = page.locator("[data-testid='toast-success']")

    def goto(self, base_url: str):
        self.page.goto(f"{base_url}/returns")

    def create_return(self, order_id: str, reason: str):
        self.order_id_input.fill(order_id)
        self.reason_select.select_option(reason)
        self.submit_btn.click()

    def expect_success(self):
        expect(self.toast).to_be_visible()
