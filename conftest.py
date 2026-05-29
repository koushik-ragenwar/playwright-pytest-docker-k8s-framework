# conftest.py

import os
import pytest
from datetime import datetime
from playwright.sync_api import Page
from config.config import Config
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utils.logger import get_logger

logger = get_logger("conftest")


def pytest_configure(config):
    """Register custom markers."""
    config.addinivalue_line("markers", "smoke: fast critical-path tests")
    config.addinivalue_line("markers", "regression: full suite — run nightly")
    config.addinivalue_line("markers", "login: all login-related tests")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Take screenshot on test failure."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            test_name = item.nodeid.replace("/", "_").replace("::", "_")
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_dir = "reports/screenshots"
            os.makedirs(screenshot_dir, exist_ok=True)
            path = f"{screenshot_dir}/{test_name}_{timestamp}.png"
            try:
                page.screenshot(path=path, full_page=True)
                logger.error(f"FAILED — screenshot: {path}")
            except Exception as e:
                logger.warning(f"Screenshot failed: {e}")


@pytest.fixture(scope="session")
def base_url() -> str:
    return Config.BASE_URL


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "viewport": {"width": 1280, "height": 720}}


@pytest.fixture(scope="function")
def login_page(page: Page, base_url: str) -> LoginPage:
    return LoginPage(page, base_url)


@pytest.fixture(scope="function")
def dashboard_page(page: Page, base_url: str) -> DashboardPage:
    return DashboardPage(page, base_url)


@pytest.fixture(scope="function")
def logged_in_page(login_page: LoginPage, dashboard_page: DashboardPage) -> DashboardPage:
    login_page.navigate().login(Config.USERNAME, Config.PASSWORD)
    dashboard_page.expect_loaded()
    return dashboard_page