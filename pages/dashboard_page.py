# pages/dashboard_page.py

from playwright.sync_api import Page, expect


class DashboardPage:
    """
    Page Object for the OrangeHRM dashboard (post-login landing page).
    """

    PATH = "/web/index.php/dashboard/index"

    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url

        # The main dashboard heading — confirms successful login
        self.dashboard_header = page.locator("h6.oxd-text--h6")

        # The user menu in the top-right corner
        self.user_dropdown = page.locator(".oxd-userdropdown-name")

    def is_loaded(self) -> bool:
        """Returns True if the dashboard URL is active."""
        return self.base_url + self.PATH in self.page.url

    def expect_loaded(self):
        """Assert that we're on the dashboard page."""
        expect(self.page).to_have_url(f"{self.base_url}{self.PATH}")
        return self

    def get_logged_in_username(self) -> str:
        """Return the username shown in the top-right dropdown."""
        return self.user_dropdown.inner_text()