from locators import LoginLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    def is_on_login_page(self) -> bool:
        return self.is_displayed(LoginLocators.LOGIN_BUTTON)

    def login(self, username: str, password: str):
        self.type_text(LoginLocators.USERNAME_INPUT, username)
        self.type_text(LoginLocators.PASSWORD_INPUT, password)
        self.click(LoginLocators.LOGIN_BUTTON)

    def get_error_message(self) -> str:
        return self.get_text(LoginLocators.ERROR_MESSAGE)
