from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, timeout: int = 12):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        self.wait.until(EC.presence_of_all_elements_located(locator))
        return self.driver.find_elements(*locator)

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
        return element

    def type_text(self, locator, text: str, clear_first: bool = True):
        element = self.find(locator)
        if clear_first:
            element.clear()
        element.send_keys(text)
        return element

    def get_text(self, locator) -> str:
        return self.find(locator).text.strip()

    def is_displayed(self, locator, timeout: int = 4) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def scroll_down_gesture(self, percent: float = 0.75):
        size = self.driver.get_window_size()
        self.driver.execute_script(
            "mobile: scrollGesture",
            {
                "left": int(size["width"] * 0.1),
                "top": int(size["height"] * 0.25),
                "width": int(size["width"] * 0.8),
                "height": int(size["height"] * 0.55),
                "direction": "down",
                "percent": percent,
            },
        )

    def scroll_to_element(self, locator, max_swipes: int = 5) -> bool:
        for _ in range(max_swipes):
            if self.is_displayed(locator, timeout=1.5):
                return True
            self.scroll_down_gesture(percent=0.75)
        return self.is_displayed(locator, timeout=1.5)
