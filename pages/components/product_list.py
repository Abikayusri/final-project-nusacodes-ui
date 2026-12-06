from locators.automationexercise_locator import Locator
from pages.components.base_component import BaseComponent


class ProductList(BaseComponent):
    def input_search(self):
        return self.by_placeholder(Locator.input_search)

    def button_search(self):
        return self.by_css(Locator.button_search)

    def title_searched_products(self):
        return self.heading(Locator.title_searched_products)

    def product_cards(self):
        return self.by_css(Locator.product_cards)

    def product_name(self, name):
        return self.product_cards().get_by_text(name, exact=True)
