from appium.webdriver.common.appiumby import AppiumBy


class LoginLocators:
    USERNAME_INPUT = (AppiumBy.ACCESSIBILITY_ID, "test-Username")
    PASSWORD_INPUT = (AppiumBy.ACCESSIBILITY_ID, "test-Password")
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-LOGIN")
    ERROR_MESSAGE = (AppiumBy.XPATH, "//*[@content-desc='test-Error message']//android.widget.TextView")


class ProductsLocators:
    PRODUCTS_HEADER = (AppiumBy.XPATH, "//android.widget.TextView[@text='PRODUCTS']")
    PRODUCT_ITEMS = (AppiumBy.ACCESSIBILITY_ID, "test-Item")
    FIRST_PRODUCT_TITLE = (AppiumBy.XPATH, "(//*[@content-desc='test-Item title'])[1]")
    ADD_TO_CART_BUTTONS = (AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART")
    SORT_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-Modal Selector Button")
    SORT_PRICE_LOW_HIGH = (AppiumBy.XPATH, "//android.widget.TextView[@text='Price (low to high)']")
    CART_ICON = (AppiumBy.ACCESSIBILITY_ID, "test-Cart")
    CART_BADGE_TEXT = (AppiumBy.XPATH, "//*[@content-desc='test-Cart']//android.widget.TextView")
    MENU_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-Menu")
    SCROLL_CONTAINER = (AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS")
    FOOTER_TERMS = (AppiumBy.XPATH, "//android.widget.TextView[contains(@text, 'Terms of Service')]")


class CartLocators:
    CART_HEADER = (AppiumBy.XPATH, "//android.widget.TextView[@text='YOUR CART']")
    CART_ITEMS = (AppiumBy.ACCESSIBILITY_ID, "test-Item")
    REMOVE_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-REMOVE")
    CHECKOUT_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-CHECKOUT")
    CONTINUE_SHOPPING_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-CONTINUE SHOPPING")


class CheckoutLocators:
    INFO_HEADER = (AppiumBy.XPATH, "//android.widget.TextView[@text='CHECKOUT: INFORMATION']")
    FIRST_NAME_INPUT = (AppiumBy.ACCESSIBILITY_ID, "test-First Name")
    LAST_NAME_INPUT = (AppiumBy.ACCESSIBILITY_ID, "test-Last Name")
    POSTAL_CODE_INPUT = (AppiumBy.ACCESSIBILITY_ID, "test-Zip/Postal Code")
    CONTINUE_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-CONTINUE")
    ERROR_MESSAGE = (AppiumBy.XPATH, "//*[@content-desc='test-Error message']//android.widget.TextView")
    OVERVIEW_HEADER = (AppiumBy.XPATH, "//android.widget.TextView[@text='CHECKOUT: OVERVIEW']")
    FINISH_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-FINISH")
    COMPLETE_HEADER = (AppiumBy.XPATH, "//android.widget.TextView[@text='THANK YOU FOR YOU ORDER']")
    BACK_HOME_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-BACK HOME")


class MenuLocators:
    ALL_ITEMS_OPTION = (AppiumBy.ACCESSIBILITY_ID, "test-ALL ITEMS")
    RESET_APP_STATE_OPTION = (AppiumBy.ACCESSIBILITY_ID, "test-RESET APP STATE")
    LOGOUT_OPTION = (AppiumBy.ACCESSIBILITY_ID, "test-LOGOUT")
    CLOSE_MENU_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-Close")
