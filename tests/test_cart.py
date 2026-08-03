from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
import time

def test_cart_shows_added_item(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")
    time.sleep(2)

    inventory_page = InventoryPage(driver)
    time.sleep(2)
    inventory_page.add_backpack_to_cart()
    time.sleep(2)
    inventory_page.go_to_cart()

    cart_page = CartPage(driver)
    assert cart_page.get_item_name() == "Sauce Labs Backpack"