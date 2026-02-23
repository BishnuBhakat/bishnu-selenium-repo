import json
from pathlib import Path

import pytest

from PageObjects.checkout_confirm import CheckoutConfirmPage
from PageObjects.shop import  ShopPage
from PageObjects.login import LoginPage
# Load JSON once
test_data_path = Path(__file__).resolve().parent.parent / "data" / "test_ecommerce.json"
with open(test_data_path) as f:
    test_data = json.load(f)
@pytest.mark.parametrize("test_list_item",test_data["data"])
def test_ecommerce(browser_invoke,test_list_item):
    driver=browser_invoke
    login_page=LoginPage(driver)
    shop_page=login_page.login(test_list_item["userEmail"],test_list_item["userPassword"])
    shop_page.add_product(test_list_item["productName"])
    shop_page.go_to_cart()
    checkout=CheckoutConfirmPage(driver)
    checkout.checkout_button()
    checkout.confirmation("in")

