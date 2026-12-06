import allure
from playwright.sync_api import expect


@allure.feature("Logout")
@allure.title("Logout setelah login")
def test_logout(logged_in, logout_actions, header):
    logout_actions.logout()
    expect(header.link_signup_login()).to_be_visible()
    expect(header.logged_in_as()).to_be_hidden()


@allure.feature("Logout")
@allure.title("Tombol Logout tidak muncul sebelum login")
def test_logout_link_hidden_before_login(logout_actions, header):
    logout_actions.open_link()
    expect(header.link_logout()).to_be_hidden()


@allure.feature("Logout")
@allure.title("Kembali ke halaman sebelumnya setelah logout tetap tidak login")
def test_back_after_logout_still_logged_out(logged_in, logout_actions, header):
    logout_actions.logout()
    logout_actions.back_after_logout()
    expect(header.link_signup_login()).to_be_visible()
    expect(header.logged_in_as()).to_be_hidden()
