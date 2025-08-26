import pytest
from pytest_bdd import given, when, then, scenarios
from pages.page_login import PageLogin
from utils.settings import USERNAME, PASSWORD

scenarios('../features/login.feature')

@pytest.fixture
def login_page(page):
    return PageLogin(page)

@given('I am on the login page')
def navigate_to_login_page(login_page):
    login_page.navigate_to_login()

@when('I enter valid username and password')
def enter_valid_credentials(login_page):
    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)

@when('I click the login button')
def click_login_button(login_page):
    login_page.click_login_button()

@then('I should be redirected to the dashboard')
def verify_dashboard_redirect(login_page):
    login_page.page.wait_for_load_state("networkidle")
    assert login_page.is_manage_link_present(), "Login failed or manage link not found"
