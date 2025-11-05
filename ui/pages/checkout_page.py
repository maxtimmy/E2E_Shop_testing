from playwright.sync_api import Page, expect

class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.address = page.get_by_placeholder("Address")
        self.city = page.get_by_placeholder("City")
        self.zip = page.get_by_placeholder("ZIP")
        self.place_order_btn = page.get_by_role("button", name="Place order")

    def expect_checkout(self):
        expect(self.place_order_btn).to_be_visible()

    def fill_address(self, address: str, city: str, zip_code: str):
        self.address.fill(address)
        self.city.fill(city)
        self.zip.fill(zip_code)

    def place_order(self):
        self.place_order_btn.click()
