import pytest
from playwright.sync_api import sync_playwright

def pytest_addoption(parser):
    parser.addoption("--headless", action="store", default="true", help="Run browser in headless mode: true or false")

@pytest.fixture(scope="session")
def browser(request):
    headless_mode = request.config.getoption("--headless").lower() == "false"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless_mode)
        yield browser
        browser.close()

@pytest.fixture(scope="function")
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()