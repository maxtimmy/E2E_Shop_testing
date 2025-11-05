from playwright.sync_api import Page, expect

class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.search_input = page.get_by_placeholder("Search products")
        self.catalog_grid = page.locator("[data-testid='catalog-grid']")

    def goto(self, base_url: str):
        self.page.goto(base_url)

    def search(self, query: str):
        self.search_input.fill(query)
        self.search_input.press("Enter")

    def expect_results(self):
        expect(self.catalog_grid).to_be_visible()
