"""PIM navigation primitives."""
from playwright.sync_api import Page, expect
from framework.core.base_page import BasePage


class PimPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.pim_menu = page.get_by_role("link", name="PIM")

    def open(self) -> None:
        self.pim_menu.click()
        expect(self.page.get_by_role("heading", name="PIM")).to_be_visible()

    def start_add_employee(self) -> None:
        self.page.get_by_role("button", name="Add").click()
        expect(self.page.get_by_role("heading", name="Add Employee")).to_be_visible()
