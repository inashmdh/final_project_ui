import pytest
from pages.login_page import LoginPage
from data.automation_data import LOGIN_DATA
from utils.config import URL_PROD

@pytest.fixture
def login(page):
    login_page = LoginPage(page)
    page.goto(URL_PROD)
    login_page.click_button_login_signup()
    login_page.fill_email(LOGIN_DATA["valid_user"]["email"])
    login_page.fill_password(LOGIN_DATA["valid_user"]["password"])
    login_page.click_button_login()
    yield page