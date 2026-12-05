import allure
from playwright.sync_api import expect
from pages.logout_page import LogoutPage
from locators.automation_locator import locator
from utils.config import URL_PROD


@allure.feature("Logout")
@allure.title("Logout setelah login")
def test_logout(login):
    logout_page = LogoutPage(login)
    logout_page.click_button_logout()
    expect(logout_page.button_login_signup()).to_be_visible()
    expect(login).to_have_url("https://www.automationexercise.com/login")


@allure.feature("Logout")
@allure.title("Tombol logout tidak muncul sebelum login (negative)")
def test_logout_button_not_visible_before_login(page):
    page.goto(URL_PROD)
    expect(page.locator(locator.button_logout)).to_have_count(0)