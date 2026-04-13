import time
import random
import os
import sys
import pytest
import csv
from datetime import datetime
from playwright.sync_api import expect
from playwright.sync_api import sync_playwright
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from pages import inventory
from pages import LoginPage
from pages import cart
from pages import Config
from pages import customer_information
from pages import checkout_overview
from utils import customer_information_csv


test_data = customer_information_csv("testdata/customer_information.csv")

def test_add_to_cart_item(page):

    login_page = LoginPage(page)

    login_page.login(Config.USERNAME, Config.PASSWORD)

    time.sleep(1)

    inventory_page = inventory(page)

    inventory_page.add_item_to_cart(inventory_page.sauce_labs_backpack_text)

    inventory_page.click_cart()

    inventory_page.item_validation(inventory_page.sauce_labs_backpack_text)

    time.sleep(3)

    page.close()

def test_remove_from_cart_item(page):

    login_page = LoginPage(page)

    login_page.login(Config.USERNAME, Config.PASSWORD)

    inventory_page = inventory(page)

    inventory_page.add_item_to_cart(inventory_page.sauce_labs_backpack_text)

    inventory_page.click_cart()

    inventory_page.item_validation(inventory_page.sauce_labs_backpack_text)

    cart_page = cart(page)

    cart_page.click_remove_cart(inventory_page.sauce_labs_backpack_text)

    assert cart_page.empty_cart_validation() == False

    page.close()

@pytest.mark.parametrize("first_name,last_name,postal_code", test_data)

def test_checkout_item(page, first_name, last_name, postal_code):

    login_page = LoginPage(page)

    login_page.login(Config.USERNAME, Config.PASSWORD)

    inventory_page = inventory(page)

    inventory_page.add_item_to_cart(inventory_page.sauce_labs_backpack_text)

    inventory_page.click_cart()

    inventory_page.item_validation(inventory_page.sauce_labs_backpack_text)

    cart_page = cart(page)

    cart_page.click_checkout_button()

    customer_information_page = customer_information(page)

    customer_information_page.fill_customer_information(first_name, last_name, postal_code)

    time.sleep(2)

    customer_information_page.click_continue_button()

    checkout_overview_page = checkout_overview(page)

    checkout_overview_page.click_finish_button()

    expect(page.get_by_text(checkout_overview_page.message_thank_you)).to_be_visible()

    page.close()

