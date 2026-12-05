import allure
from playwright.sync_api import expect
from pages.login_page import LoginPage
from data.automation_data import LOGIN_DATA
from utils.config import URL_PROD


def do_login(page, data):
    login_page = LoginPage(page)
    page.goto(URL_PROD)
    login_page.click_button_login_signup()
    login_page.fill_email(data["email"])
    login_page.fill_password(data["password"])
    login_page.click_button_login()
    return login_page


@allure.feature("Login")
@allure.title("Login dengan data valid")
def test_login_using_valid_data(page):
    login_page = do_login(page, LOGIN_DATA["valid_user"])
    expect(login_page.logged_in_label()).to_contain_text(LOGIN_DATA["valid_user"]["name"])


@allure.feature("Login")
@allure.title("Login dengan email valid dan password salah")
def test_login_using_valid_email_invalid_password(page):
    login_page = do_login(page, LOGIN_DATA["valid_email_invalid_password"])
    expect(login_page.error_message()).to_be_visible()


@allure.feature("Login")
@allure.title("Login dengan email salah dan password valid")
def test_login_using_invalid_email_valid_password(page):
    login_page = do_login(page, LOGIN_DATA["invalid_email_valid_password"])
    expect(login_page.error_message()).to_be_visible()


@allure.feature("Login")
@allure.title("Login dengan email salah dan password salah")
def test_login_using_invalid_email_invalid_password(page):
    login_page = do_login(page, LOGIN_DATA["invalid_email_invalid_password"])
    expect(login_page.error_message()).to_be_visible()