import allure
from playwright.sync_api import expect
from pages.search_page import SearchPage
from data.automation_data import SEARCH_DATA
from utils.config import URL_PROD


def do_search(page, keyword):
    search_page = SearchPage(page)
    page.goto(URL_PROD + "products")
    search_page.fill_search(keyword)
    search_page.click_button_search()
    return search_page


@allure.feature("Search")
@allure.title("Search dengan keyword valid")
def test_search_using_valid_keyword(page):
    search_page = do_search(page, SEARCH_DATA["valid_keyword"])
    expect(search_page.title_searched()).to_be_visible()
    expect(search_page.product_items().first).to_be_visible()
    expect(search_page.product_names().first).to_contain_text(
        SEARCH_DATA["valid_keyword"], ignore_case=True
    )


@allure.feature("Search")
@allure.title("Search dengan keyword tidak ada (negative)")
def test_search_using_invalid_keyword(page):
    search_page = do_search(page, SEARCH_DATA["invalid_keyword"])
    expect(search_page.title_searched()).to_be_visible()
    expect(search_page.product_items()).to_have_count(0)