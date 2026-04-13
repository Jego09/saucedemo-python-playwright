from utils.utils import BasePage
from utils.config import Config

class LoginPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        # Locators
        self.username_input = "#user-name"
        self.password_input = "#password"
        self.login_button = "#login-button"
        self.error_locator = ".error-message-container"
        self.error_message_blank = "Epic sadface: Username is required"
        self.error_message_wrong_password = "Epic sadface: Username and password do not match any user in this service"


    def login(self, username, password):
        self.page.goto(Config.BASE_URL)
        self.fill(self.username_input, username)
        self.fill(self.password_input, password)
        self.click(self.login_button)

    