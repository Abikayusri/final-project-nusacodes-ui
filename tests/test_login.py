import re

import allure
import pytest
from playwright.sync_api import expect

from data.automationexercise_data import LOGIN_DATA


@allure.feature("Login")
@allure.title("Login dengan data valid")
def test_login_using_valid_data(login_actions, header):
    user = LOGIN_DATA["valid_user"]
    login_actions.login(user["email"], user["password"])
    expect(header.logged_in_as()).to_contain_text(user["name"])


@allure.feature("Login")
@allure.title("Login dengan data tidak valid: {case}")
@pytest.mark.parametrize("case", [
    "valid_email_invalid_password",
    "unregistered_email",
    "invalid_email_invalid_password",
])
def test_login_using_invalid_data(login_actions, login_form, header, case):
    data = LOGIN_DATA[case]
    login_actions.login(data["email"], data["password"])
    expect(login_form.error_message()).to_be_visible()
    expect(header.logged_in_as()).to_be_hidden()


@allure.feature("Login")
@allure.title("Login dengan field kosong")
def test_login_using_empty_fields(login_actions, login_form, header, page):
    data = LOGIN_DATA["empty_fields"]
    login_actions.login(data["email"], data["password"])
    # Browser blocks submit via HTML5 `required`, so no server error message appears.
    expect(page).to_have_url(re.compile(r"/login$"))
    assert login_form.input_email().evaluate("el => el.validity.valueMissing")
    expect(header.logged_in_as()).to_be_hidden()
