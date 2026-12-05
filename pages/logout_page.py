from locators.automation_locator import locator

class LogoutPage:
    def __init__(self, page):
        self.page = page

    def click_button_logout(self):
        self.page.locator(locator.button_logout).click()

    def button_login_signup(self):
        return self.page.locator(locator.button_login_signup)