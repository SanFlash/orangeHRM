"""Shared browser fixtures and Allure failure evidence."""
from pathlib import Path
import allure
import pytest
from playwright.sync_api import Browser, BrowserContext, Page, sync_playwright
from config.settings import get_settings
from config.logging_config import configure_logging

settings = get_settings()
TRACE_DIR = Path("test-results/traces")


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
def context(browser: BrowserContext, request: pytest.FixtureRequest) -> BrowserContext:
    context = browser.new_context(viewport={"width": 1440, "height": 1000})
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    yield context

    report = getattr(request.node, "rep_call", None)
    if report is not None and report.failed:
        TRACE_DIR.mkdir(parents=True, exist_ok=True)
        trace_path = TRACE_DIR / f"{request.node.name}.zip"
        try:
            context.tracing.stop(path=str(trace_path))
            allure.attach.file(str(trace_path), name="Playwright trace",
                               attachment_type="application/zip")
        except Exception as exc:
            allure.attach(str(exc), name="Trace capture error",
                          attachment_type=allure.attachment_type.TEXT)
    else:
        context.tracing.stop()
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
    setattr(item, f"rep_{report.when}", report)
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
