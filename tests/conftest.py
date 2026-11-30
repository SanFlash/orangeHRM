"""Shared browser fixtures and Allure failure evidence."""
import allure
import pytest
from playwright.sync_api import Browser, BrowserContext, Page, sync_playwright
from config.settings import get_settings
from config.logging_config import configure_logging

settings = get_settings()


def pytest_configure() -> None:
    configure_logging()


@pytest.fixture(scope="session")
def browser() -> Browser:
    with sync_playwright() as playwright:
        browser_type = getattr(playwright, settings.browser, None)
        if browser_type is None:
            raise ValueError(f"Unsupported browser: {settings.browser}")
        instance = browser_type.launch(headless=settings.headless, slow_mo=settings.slow_mo)
        yield instance
        instance.close()


@pytest.fixture
def context(browser: Browser) -> BrowserContext:
    context = browser.new_context(viewport={"width": 1440, "height": 1000})
    yield context
    context.close()


@pytest.fixture
def page(context: BrowserContext) -> Page:
    page = context.new_page()
    page.set_default_timeout(settings.default_timeout_ms)
    page.set_default_navigation_timeout(settings.navigation_timeout_ms)
    yield page


@pytest.fixture
def app_settings():
    return settings


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return
    page = item.funcargs.get("page")
    if page is not None:
        try:
            allure.attach(page.screenshot(full_page=True), name="Failure screenshot",
                          attachment_type=allure.attachment_type.PNG)
        except Exception as exc:
            allure.attach(str(exc), name="Screenshot capture error",
                          attachment_type=allure.attachment_type.TEXT)
