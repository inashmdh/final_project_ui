from locators.automation_locator import locator

class LoginPage:
    def __init__(self, page):
        self.page = page

    def click_button_login_signup(self):
        self.page.locator(locator.button_login_signup).click()

    def fill_email(self, email):
        self.page.locator(locator.input_email).fill(email)

    def fill_password(self, password):
        self.page.locator(locator.input_password).fill(password)

    def click_button_login(self):
        self.page.locator(locator.button_login).click()

    def logged_in_label(self):
        return self.page.locator(locator.logged_in_as)

    def error_message(self):
        return self.page.locator(locator.error_message)