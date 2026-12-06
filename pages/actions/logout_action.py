import allure

from pages.actions.base_action import BaseAction


class LogoutActions(BaseAction):
    @allure.step("Klik Logout")
    def logout(self):
        self.header.link_logout().click()

    @allure.step("Kembali ke halaman sebelumnya lalu reload")
    def back_after_logout(self):
        self.back_action()