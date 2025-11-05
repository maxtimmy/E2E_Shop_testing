from playwright.sync_api import Page, expect

class AuthPage:
    def __init__(self, page: Page):
        self.page = page
        self.email = page.get_by_placeholder("Email")
        self.password = page.get_by_placeholder("Password")
        self.register_link = page.get_by_role("link", name="Register")
        self.name = page.get_by_placeholder("Full name")
        self.submit_btn = page.get_by_role("button", name="Submit")

    def goto_login(self, base_url: str):
        self.page.goto(f"{base_url}/login")

    def goto_register(self, base_url: str):
        self.page.goto(f"{base_url}/register")

    def register(self, name: str, email: str, password: str):
        self.name.fill(name)
        self.email.fill(email)
        self.password.fill(password)
        self.submit_btn.click()

    def login(self, email: str, password: str):
        self.email.fill(email)
        self.password.fill(password)
        self.submit_btn.click()

    def expect_logged_in(self):
        expect(self.page.get_by_role("link", name="My account")).to_be_visible()
