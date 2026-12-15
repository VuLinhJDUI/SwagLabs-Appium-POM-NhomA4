from locators import CheckoutLocators
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    def is_info_page_loaded(self) -> bool:
        return self.is_displayed(CheckoutLocators.INFO_HEADER)

    def fill_customer_info(self, first_name: str, last_name: str, postal_code: str):
        self.type_text(CheckoutLocators.FIRST_NAME_INPUT, first_name)
        self.type_text(CheckoutLocators.LAST_NAME_INPUT, last_name)
        self.type_text(CheckoutLocators.POSTAL_CODE_INPUT, postal_code)

    def continue_to_overview(self):
        self.click(CheckoutLocators.CONTINUE_BUTTON)

    def get_error_message(self) -> str:
        return self.get_text(CheckoutLocators.ERROR_MESSAGE)

    def finish_order(self):
        self.scroll_to_element(CheckoutLocators.FINISH_BUTTON, max_swipes=3)
        self.click(CheckoutLocators.FINISH_BUTTON)

    def is_order_complete(self) -> bool:
        return self.is_displayed(CheckoutLocators.COMPLETE_HEADER)

    def get_complete_message(self) -> str:
        return self.get_text(CheckoutLocators.COMPLETE_HEADER)
