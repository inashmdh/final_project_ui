class locator:
    # Navbar
    button_login_signup = "a[href='/login']"
    button_logout = "a[href='/logout']"
    button_products = "a[href='/products']"
    logged_in_as = "li:has-text('Logged in as')"

    # Login
    input_email = "[data-qa='login-email']"
    input_password = "[data-qa='login-password']"
    button_login = "[data-qa='login-button']"
    error_message = "p:has-text('Your email or password is incorrect!')"

    # Search
    input_search = "#search_product"
    button_search = "#submit_search"
    title_searched = "h2.title:has-text('Searched Products')"
    product_items = ".features_items .productinfo"
    product_names = ".features_items .productinfo p"