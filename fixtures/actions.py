import pytest

from data.automationexercise_data import LOGIN_DATA
from pages.actions.login_action import LoginActions
from pages.actions.logout_action import LogoutActions
from pages.actions.search_action import SearchActions


@pytest.fixture()
def login_actions(page):
    return LoginActions(page)

@pytest.fixture()
def logout_actions(page):
    return LogoutActions(page)

@pytest.fixture()
def search_actions(page):
    return SearchActions(page)

@pytest.fixture
def logged_in(login_actions):
    user = LOGIN_DATA["valid_user"]
    login_actions.login(user["email"], user["password"])