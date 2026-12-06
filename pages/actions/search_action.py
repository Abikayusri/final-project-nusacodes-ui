import allure

from pages.actions.base_action import BaseAction
from pages.components.product_list import ProductList


class SearchActions(BaseAction):
    def __init__(self, page):
        super().__init__(page)
        self.products = ProductList(page)

    def search(self, keyword):
        with allure.step(f"Cari produk: {keyword}"):
            with allure.step("Buka halaman Products"):
                self.open_link("/products")
            with allure.step(f"Isi kata kunci: {keyword}"):
                self.products.input_search().fill(keyword)
            with allure.step("Klik tombol search"):
                self.products.button_search().click()