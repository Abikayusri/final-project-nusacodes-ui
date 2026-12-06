import allure
from playwright.sync_api import expect

from data.automationexercise_data import SEARCH_DATA


@allure.feature("Search")
@allure.title("Cari produk yang tersedia")
def test_search_existing_product(search_actions, product_list):
    keyword = SEARCH_DATA["existing_product"]
    search_actions.search(keyword)
    expect(product_list.title_searched_products()).to_be_visible()
    expect(product_list.product_name(keyword)).to_be_visible()


@allure.feature("Search")
@allure.title("Cari produk yang tidak tersedia")
def test_search_unknown_product(search_actions, product_list):
    search_actions.search(SEARCH_DATA["unknown_product"])
    expect(product_list.title_searched_products()).to_be_visible()
    expect(product_list.product_cards()).to_have_count(0)
