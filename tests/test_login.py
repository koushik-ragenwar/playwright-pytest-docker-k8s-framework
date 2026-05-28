# tests/test_login.py

import pytest                          # the testing framework
from playwright.sync_api import Page   # 'Page' represents one browser tab

# The URL of the site we're testing
BASE_URL = "https://opensource-demo.orangehrmlive.com"


def test_login_successful(page: Page):
    """
    Test that a valid user can log in and reach the dashboard.
    'page' is injected by pytest-playwright automatically — it's a fresh
    browser tab, ready for us to use.
    """

    # STEP 1 — Navigate to the login page
    # This is like typing a URL in your browser's address bar
    page.goto(f"{BASE_URL}/web/index.php/auth/login")

    # STEP 2 — Find the username field and type into it
    # get_by_placeholder finds an <input> whose placeholder text matches
    page.get_by_placeholder("Username").fill("Admin")

    # STEP 3 — Find the password field and type into it
    page.get_by_placeholder("Password").fill("admin123")

    # STEP 4 — Click the Login button
    # get_by_role finds elements by their semantic role (button, link, etc.)
    page.get_by_role("button", name="Login").click()

    # STEP 5 — Assert we're now on the dashboard
    # expect() is Playwright's built-in assertion engine.
    # It automatically waits (up to 30s) for the condition to become true.
    # This is much better than time.sleep()!
    from playwright.sync_api import expect
    expect(page).to_have_url(f"{BASE_URL}/web/index.php/dashboard/index")


def test_login_with_wrong_password(page: Page):
    """
    Test that an invalid password shows an error message.
    A good test suite tests BOTH happy paths AND sad paths.
    """
    from playwright.sync_api import expect

    page.goto(f"{BASE_URL}/web/index.php/auth/login")
    page.get_by_placeholder("Username").fill("Admin")
    page.get_by_placeholder("Password").fill("wrongpassword")
    page.get_by_role("button", name="Login").click()

    # Assert the error alert appears
    expect(page.get_by_text("Invalid credentials")).to_be_visible()