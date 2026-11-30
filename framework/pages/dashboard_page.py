"""Dashboard page object."""
from playwright.sync_api import Page, expect
from framework.core.base_page import BasePage


class DashboardPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.dashboard_heading = page.get_by_role("heading", name="Dashboard")

    def expect_loaded(self) -> None:
        expect(self.dashboard_heading).to_be_visible()
        expect(self.page.locator("header")).to_be_visible()
