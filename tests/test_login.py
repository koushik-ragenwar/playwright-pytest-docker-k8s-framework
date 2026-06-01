import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from config.config import Config
from utils.logger import get_logger

logger = get_logger(__name__)


class TestLogin:

    @pytest.mark.smoke
    @pytest.mark.login
    def test_successful_login(self, login_page: LoginPage, dashboard_page: DashboardPage):
        """Happy path — valid credentials lead to dashboard."""
        logger.info("Starting test: successful login")
        login_page.navigate().login(Config.USERNAME, Config.PASSWORD)
        dashboard_page.expect_loaded()
        logger.info("Test passed: dashboard loaded after login")

    @pytest.mark.smoke
    @pytest.mark.login
    def test_invalid_password_shows_error(self, login_page: LoginPage):
        """Sad path — wrong password shows error."""
        logger.info("Starting test: invalid password")
        login_page.navigate().login(Config.USERNAME, "wrong_password_123")
        login_page.expect_error_visible()

    @pytest.mark.regression
    @pytest.mark.login
    def test_empty_credentials_shows_error(self, login_page: LoginPage):
        """Edge case — submitting empty form."""
        logger.info("Starting test: empty credentials")
        login_page.navigate()
        login_page.login_button.click()
        expect(login_page.page.locator(".oxd-input-field-error-message").first).to_be_visible()

    @pytest.mark.smoke
    def test_logged_in_user_sees_dashboard(self, logged_in_page: DashboardPage):
        """Compound fixture test — starts already logged in."""
        assert logged_in_page.is_loaded()