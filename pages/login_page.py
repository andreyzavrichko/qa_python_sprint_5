from locators.locators import *
from .base_page import BasePage


class AuthPage(BasePage):
    def click_no_account(self):
        self.click(NO_ACCOUNT_BUTTON)

    def fill_email(self, email):
        self.send_keys(EMAIL_INPUT, email)

    def fill_password(self, password):
        self.send_keys(PASSWORD_INPUT, password)

    def fill_confirm_password(self, password):
        self.send_keys(CONFIRM_PASSWORD_INPUT, password)

    def click_login(self):
        self.click(LOGIN_BUTTON)

    def click_create_account(self):
        self.click(CREATE_ACCOUNT_BUTTON)

    def get_error_message(self):
        return self.get_text(LABEL_ERROR).strip()

    def get_password_mismatch_error(self):
        return self.get_text(ERROR_MESSAGE)
