from pages.login_page import LoginPage


def test_successful_login(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")
    assert "inventory" in driver.current_url

def test_loked_out_user_shows_error(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("locked_out_user", "secret_sauce")

    assert login_page.get_error_message() == "Epic sadface: Sorry, this user has been locked out."
    