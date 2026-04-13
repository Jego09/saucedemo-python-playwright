from playwright.sync_api import expect
from playwright.sync_api import sync_playwright
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from pages import LoginPage
from pages import inventory
from utils import Config
from utils import BasePage



def test_sauce_demo_title(page):
    """Verify the title of the Sauce Demo homepage."""
    page.goto(Config.BASE_URL)

    base_page = BasePage(page)

    expect(page).to_have_title(base_page.page_title)

    page.close()

def test_valid_login(page):
    """Verify a user can log in with valid credentials."""
    login_page = LoginPage(page)

    login_page.login(Config.USERNAME, Config.PASSWORD)

    inventory_page = inventory(page)

    expect(page.locator(inventory_page.sauce_labs_backpack_item)).to_be_visible()

    page.close()

def test_invalid_login(page):
    """Verify a user cannot log in with invalid credentials."""
    login_page = LoginPage(page)

    login_page.login("invalid_user", "invalid_password")

    expect(page.locator(login_page.error_locator)).to_contain_text(login_page.error_message_wrong_password)

    page.close()

def test_empty_login(page):
    """Verify a user cannot log in with empty credentials."""
    login_page = LoginPage(page)

    login_page.login("", "")

    expect(page.locator(login_page.error_locator)).to_contain_text(login_page.error_message_blank)

    page.close()
