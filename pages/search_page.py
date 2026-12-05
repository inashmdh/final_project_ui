from locators.automation_locator import locator

class SearchPage:
    def __init__(self, page):
        self.page = page

    def click_button_products(self):
        self.page.locator(locator.button_products).click()

    def fill_search(self, keyword):
        self.page.locator(locator.input_search).fill(keyword)

    def click_button_search(self):
        self.page.locator(locator.button_search).click()

    def title_searched(self):
        return self.page.locator(locator.title_searched)

    def product_items(self):
        return self.page.locator(locator.product_items)

    def product_names(self):
        return self.page.locator(locator.product_names)