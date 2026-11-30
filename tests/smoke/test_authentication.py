"""Authentication smoke coverage."""
import allure
import pytest
from framework.pages.login_page import LoginPage
from framework.pages.dashboard_page import DashboardPage


@pytest.mark.smoke
@allure.epic("OrangeHRM")
@allure.feature("Authentication")
@allure.story("Authorized user login")
@allure.severity(allure.severity_level.CRITICAL)
def test_authorized_user_can_login(page, app_settings):
    if not app_settings.has_credentials:
        pytest.skip("Set ORANGEHRM_USERNAME and ORANGEHRM_PASSWORD for authenticated tests.")
    login = LoginPage(page)
    with allure.step("Open OrangeHRM login page"):
        login.open(app_settings.base_url)
    with allure.step("Submit configured credentials"):
        login.login(app_settings.username, app_settings.password)
    with allure.step("Verify dashboard"):
        DashboardPage(page).expect_loaded()


@pytest.mark.smoke
@allure.epic("OrangeHRM")
@allure.feature("Authentication")
@allure.story("Login page availability")
def test_login_page_is_available(page, app_settings):
    LoginPage(page).open(app_settings.base_url)
    assert page.get_by_placeholder("Username").is_visible()
    assert page.get_by_placeholder("Password").is_visible()
    assert page.get_by_role("button", name="Login").is_visible()


@pytest.mark.negative
@allure.epic("OrangeHRM")
@allure.feature("Authentication")
@allure.story("Invalid credentials")
def test_invalid_credentials_show_error(page, app_settings):
    login = LoginPage(page)
    login.open(app_settings.base_url)
    login.login("invalid_user_automation", "invalid_password_automation")
    login.expect_login_error()
