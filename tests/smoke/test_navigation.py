"""Read-only module navigation checks."""
import pytest
import allure
from framework.workflows.authentication import AuthenticationWorkflow
from framework.pages.pim_page import PimPage
from framework.pages.leave_page import LeavePage


@pytest.mark.smoke
@pytest.mark.parametrize("module_page,module_name", [(PimPage, "PIM"), (LeavePage, "Leave")])
@allure.epic("OrangeHRM")
@allure.feature("Module navigation")
def test_core_module_navigation(page, app_settings, module_page, module_name):
    if not app_settings.has_credentials:
        pytest.skip("Credentials required for module navigation.")
    AuthenticationWorkflow(page, app_settings).login()
    module_page(page).open()
    assert page.get_by_role("heading", name=module_name).is_visible()
