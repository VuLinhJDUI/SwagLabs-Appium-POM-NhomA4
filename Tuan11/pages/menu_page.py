from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from locators import MenuLocators
from pages.base_page import BasePage


class MenuPage(BasePage):
    def reset_app_state(self):
        self.click(MenuLocators.RESET_APP_STATE_OPTION)
        try:
            self.wait.until(
                EC.invisibility_of_element_located(MenuLocators.RESET_APP_STATE_OPTION)
            )
        except TimeoutException:
            try:
                self.click(MenuLocators.CLOSE_MENU_BUTTON)
            except (TimeoutException, StaleElementReferenceException):
                pass

    def logout(self):
        self.click(MenuLocators.LOGOUT_OPTION)