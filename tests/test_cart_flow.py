from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

def test_add_to_cart_flow(driver):

    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    cart = CartPage(driver)

    # Step 1: Open & Login
    login.open()
    login.login("standard_user", "secret_sauce")

    # Step 2: Add product
    inventory.add_product_to_cart()

    # Step 3: Open Cart
    inventory.open_cart()

    # Step 4: Verify
    assert cart.is_product_in_cart()