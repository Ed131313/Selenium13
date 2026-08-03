from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
import time

def test_add_item_to_cart(driver):
    login_page = LoginPage(driver)
    login_page.load()
    time.sleep(2);
    login_page.login("standard_user", "secret_sauce")
    time.sleep(2);
    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack_to_cart()
    time.sleep(2);
    assert inventory_page.get_cart_count() == "1"