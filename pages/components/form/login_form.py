from locators.automationexercise_locator import Locator
from pages.components.base_component import BaseComponent


class LoginForm(BaseComponent):
    def input_email(self):
        return self.by_test_id(Locator.input_login_email)

    def input_password(self):
        return self.by_test_id(Locator.input_login_password)

    def button_login(self):
        return self.by_test_id(Locator.button_login)

    def error_message(self):
        return self.by_text(Locator.text_error_login)
