class BaseComponent:
    def __init__(self, page):
        self.page = page

    def by_role(self, role, name=None, exact=True):
        return self.page.get_by_role(role, name=name, exact=exact)

    def by_test_id(self, test_id):
        return self.page.get_by_test_id(test_id)

    def by_placeholder(self, placeholder):
        return self.page.get_by_placeholder(placeholder, exact=True)

    def by_text(self, value, exact=False):
        return self.page.get_by_text(value, exact=exact)

    def by_css(self, selector):
        return self.page.locator(selector)

    def link(self, name):
        return self.by_role("link", name, exact=False)

    def heading(self, name):
        return self.by_role("heading", name)
