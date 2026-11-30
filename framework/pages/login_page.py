"""OrangeHRM login page object."""
from playwright.sync_api import Page, expect
from framework.core.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.username = page.get_by_placeholder("Username")
        self.password = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")

    def open(self, base_url: str) -> None:
        self.page.goto(base_url.rstrip("/") + "/web/index.php/auth/login", wait_until="domcontentloaded")

    def login(self, username: str, password: str) -> None:
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()

    def expect_login_error(self) -> None:
        expect(self.page.get_by_text("Invalid credentials")).to_be_visible()
