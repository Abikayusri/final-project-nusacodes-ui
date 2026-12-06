import pytest

from pages.components.form.login_form import LoginForm
from pages.components.header import Header
from pages.components.product_list import ProductList

@pytest.fixture()
def header(page):
    return Header(page)

@pytest.fixture()
def login_form(page):
    return LoginForm(page)

@pytest.fixture()
def product_list(page):
    return ProductList(page)