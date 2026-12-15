from locators import ProductsLocators
from pages.base_page import BasePage


class ProductsPage(BasePage):
    def is_loaded(self) -> bool:
        return self.is_displayed(ProductsLocators.PRODUCTS_HEADER)

    def get_first_product_rect(self) -> dict:
        first_item = self.find_all(ProductsLocators.PRODUCT_ITEMS)[0]
        return {"location": first_item.location, "size": first_item.size}

    def sort_price_low_to_high(self):
        self.click(ProductsLocators.SORT_BUTTON)
        self.click(ProductsLocators.SORT_PRICE_LOW_HIGH)

    def scroll_to_footer(self) -> bool:
        return self.scroll_to_element(ProductsLocators.FOOTER_TERMS, max_swipes=5)

    def add_first_product_to_cart(self):
        buttons = self.find_all(ProductsLocators.ADD_TO_CART_BUTTONS)
        buttons[0].click()

    def get_cart_badge_count(self) -> int:
        if not self.is_displayed(ProductsLocators.CART_BADGE_TEXT, timeout=2):
            return 0
        text = self.get_text(ProductsLocators.CART_BADGE_TEXT)
        return int(text) if text.isdigit() else 0

    def open_cart(self):
        self.click(ProductsLocators.CART_ICON)

    def open_menu(self):
        self.click(ProductsLocators.MENU_BUTTON)
