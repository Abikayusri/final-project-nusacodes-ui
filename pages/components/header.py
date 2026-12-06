from locators.automationexercise_locator import Locator
from pages.components.base_component import BaseComponent


class Header(BaseComponent):
    def link_signup_login(self):
        return self.link(Locator.link_signup_login)

    def link_logout(self):
        return self.link(Locator.link_logout)

    def logged_in_as(self):
        return self.by_text(Locator.text_logged_in_as)
