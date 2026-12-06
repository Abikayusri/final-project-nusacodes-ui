import allure

from pages.actions.base_action import BaseAction
from pages.components.form.login_form import LoginForm


class LoginActions(BaseAction):
    def __init__(self, page):
        super().__init__(page)
        self.form = LoginForm(page)

    def login(self, email, password):
        allure.dynamic.parameter("email", email)
        allure.dynamic.parameter("password", password, mode=allure.parameter_mode.MASKED)
        with allure.step(f"Login dengan email: {email}"):
            with allure.step("Buka halaman utama"):
                self.open_link()
            with allure.step("Klik Signup / Login"):
                self.header.link_signup_login().click()
            with allure.step(f"Isi Email: {email}"):
                self.form.input_email().fill(email)
            with allure.step("Isi password: ******"):
                self.form.input_password().fill(password)
            with allure.step("Klik tombol Login"):
                self.form.button_login().click()
