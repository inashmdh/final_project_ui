import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()
        # blok iklan supaya tidak menghalangi klik
        for pattern in [
            "**/*googlesyndication*",
            "**/*doubleclick*",
            "**/*googleads*",
            "**/*pagead*",
            "**/*adservice*",
        ]:
            page.route(pattern, lambda route: route.abort())
        yield page
        browser.close()