from playwright.sync_api import Page
from utils.settings import URL

class PageLogin:
    def __init__(self, page: Page):
        self.page = page
        
        self.manage_link = "a[href='/Manage'][title='Manage']:has-text('Hello admin!')"
        self.buttonLogin = "#loginIn"
        self.inputUsername = "#UserName"
        self.inputPassword = "#Password"

    def navigate_to_login(self):
        self.page.goto(URL)

    def enter_username(self, username):
        self.page.locator(self.inputUsername).fill(username)

    def enter_password(self, password):
        self.page.locator(self.inputPassword).fill(password)

    def click_login_button(self):
        self.page.wait_for_selector("#loginIn", state="visible")
        self.page.locator(self.buttonLogin).click()  

    def is_manage_link_present(self) -> bool:
        return self.page.locator(self.manage_link).count() > 0