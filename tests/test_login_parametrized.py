# tests/test_login_parametrized.py

import pytest
from pages.login_page import LoginPage
from utils.logger import get_logger

logger = get_logger(__name__)

# Each tuple is (username, password, expected_outcome)
INVALID_LOGIN_DATA = [
    ("Admin",    "wrongpass",  "invalid credentials"),
    ("",         "admin123",   "empty username"),
    ("Admin",    "",           "empty password"),
    ("unknown",  "admin123",   "unknown user"),
]


class TestLoginParametrized:

    @pytest.mark.parametrize(
        "username, password, scenario",
        INVALID_LOGIN_DATA,
        ids=[d[2] for d in INVALID_LOGIN_DATA]  # human-readable test IDs
    )
    @pytest.mark.regression
    def test_invalid_logins_show_errors(
        self,
        login_page: LoginPage,
        username: str,
        password: str,
        scenario: str
    ):
        """
        One test function, four test cases — all auto-generated.
        'ids' gives each case a readable name in the report.
        """
        logger.info(f"Testing scenario: '{scenario}' | user='{username}'")
        login_page.navigate().login(username, password)

        # For all invalid cases, some form of error should appear
        # Either an alert or a field validation message
        error_locator = login_page.page.locator(
            ".oxd-alert-content-text, .oxd-input-field-error-message"
        )
        error_locator.first.wait_for(state="visible", timeout=5000)
        logger.info(f"Scenario '{scenario}' correctly showed error")