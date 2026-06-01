# pages/login_page.py

from playwright.sync_api import Page, expect
from utils.logger import get_logger

logger = get_logger(__name__)   # __name__ = "pages.login_page"


class LoginPage:

    PATH = "/web/index.php/auth/login"

    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url
        self.username_input = page.get_by_placeholder("Username")
        self.password_input = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.error_alert = page.locator(".oxd-alert-content-text")

    def navigate(self):
        url = f"{self.base_url}{self.PATH}"
        logger.info(f"Navigating to login page: {url}")
        self.page.goto(url)
        logger.debug("Login page loaded successfully")
        return self

    def login(self, username: str, password: str):
        logger.info(f"Attempting login with username: '{username}'")
        self.username_input.fill(username)
        # Never log the actual password — security best practice
        self.password_input.fill(password)
        logger.debug("Credentials entered — clicking login button")
        self.login_button.click()
        logger.info("Login button clicked")
        return self

    def get_error_message(self) -> str:
        text = self.error_alert.inner_text()
        logger.debug(f"Error message text: '{text}'")
        return text

    def expect_error_visible(self):
        logger.info("Asserting error alert is visible")
        expect(self.error_alert).to_be_visible()
        return self