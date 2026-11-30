"""Leave module page object."""
from playwright.sync_api import Page, expect
from framework.core.base_page import BasePage


class LeavePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.leave_menu = page.get_by_role("link", name="Leave")

    def open(self) -> None:
        self.leave_menu.click()
        expect(self.page.get_by_role("heading", name="Leave")).to_be_visible()
