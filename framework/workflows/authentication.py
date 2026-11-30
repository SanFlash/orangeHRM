"""Authentication business workflow."""
import allure
from playwright.sync_api import Page
from config.settings import Settings
from framework.pages.login_page import LoginPage
from framework.pages.dashboard_page import DashboardPage


class AuthenticationWorkflow:
    def __init__(self, page: Page, settings: Settings) -> None:
        self.page = page
        self.settings = settings

    @allure.step("Authenticate as configured OrangeHRM user")
    def login(self) -> DashboardPage:
        if not self.settings.has_credentials:
            raise RuntimeError("ORANGEHRM_USERNAME and ORANGEHRM_PASSWORD must be configured.")
        login_page = LoginPage(self.page)
        login_page.open(self.settings.base_url)
        login_page.login(self.settings.username, self.settings.password)
        dashboard = DashboardPage(self.page)
        dashboard.expect_loaded()
        return dashboard
