from pages.components.header import Header
from utils.config import URL_PROD

class BaseAction:
    def __init__(self, page):
        self.page = page
        self.header = Header(page)

    def open_link(self, path=""):
        self.page.goto(f"{URL_PROD}{path}")

    def back_action(self):
        self.page.go_back()
        self.page.reload()