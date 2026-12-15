from locators import CartLocators
from pages.base_page import BasePage


class CartPage(BasePage):
    def is_loaded(self) -> bool:
        return self.is_displayed(CartLocators.CART_HEADER)

    def get_item_count(self) -> int:
        if not self.is_displayed(CartLocators.CART_ITEMS, timeout=2):
            return 0
        return len(self.find_all(CartLocators.CART_ITEMS))

    def remove_first_item(self):
        self.click(CartLocators.REMOVE_BUTTON)

    def proceed_to_checkout(self):
        self.click(CartLocators.CHECKOUT_BUTTON)
