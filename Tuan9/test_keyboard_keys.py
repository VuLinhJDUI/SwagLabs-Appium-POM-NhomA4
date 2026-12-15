import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.extensions.android.nativekey import AndroidKey
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture(scope="function")
def driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.app_package = "com.swaglabsmobileapp"
    options.app_activity = ".MainActivity"
    options.app_wait_activity = "*"
    options.adb_exec_timeout = 60000
    options.no_reset = False

    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    yield driver
    driver.quit()


def navigate_to_checkout_info(driver, wait):
    """Hàm phụ trợ: Đăng nhập, thêm 1 sản phẩm và mở màn hình CHECKOUT: INFORMATION"""
    wait.until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Username"))
    ).send_keys("standard_user")
    wait.until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Password"))
    ).send_keys("secret_sauce")
    wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-LOGIN"))
    ).click()

    # Thêm sản phẩm đầu tiên vào giỏ hàng
    add_btns = wait.until(
        EC.presence_of_all_elements_located((AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART"))
    )
    add_btns[0].click()

    # Mở giỏ hàng và bấm CHECKOUT
    wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-Cart"))
    ).click()
    wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-CHECKOUT"))
    ).click()


def test_login_virtual_keyboard_and_special_keys(driver):
    """
    TC01 (Positive): Kiểm tra is_keyboard_shown, hide_keyboard, send_keys,
    press_keycode với AndroidKey.TAB và AndroidKey.ENTER tại màn hình Đăng nhập.
    """
    wait = WebDriverWait(driver, 15)

    username_field = wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-Username"))
    )
    # Chạm vào ô nhập liệu để kích hoạt bàn phím ảo
    username_field.click()

    # Kiểm tra trạng thái bàn phím ảo và thực hiện ẩn bàn phím nếu đang hiển thị
    kb_visible = driver.is_keyboard_shown()
    print(f"\n[INFO] Trạng thái bàn phím ảo sau khi click Username: {kb_visible}")
    if kb_visible:
        driver.hide_keyboard()
        assert not driver.is_keyboard_shown(), "Lỗi: Bàn phím ảo chưa được ẩn sau khi gọi hide_keyboard()."
        print("[INFO] Đã ẩn bàn phím ảo thành công.")

    # Nhập Username bằng send_keys
    username_field.click()
    username_field.send_keys("standard_user")

    # Dùng phím thiết bị AndroidKey.TAB để chuyển tiêu điểm sang ô Password
    driver.press_keycode(AndroidKey.TAB)
    password_field = wait.until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Password"))
    )
    password_field.send_keys("secret_sauce")

    # Gửi phím AndroidKey.ENTER để xác nhận nhập liệu
    driver.press_keycode(AndroidKey.ENTER)

    # Nếu giao diện chưa tự submit bằng phím ENTER trên máy ảo, bấm nút LOGIN để hoàn tất
    if driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-LOGIN"):
        if driver.is_keyboard_shown():
            driver.hide_keyboard()
        driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-LOGIN").click()

    products_header = wait.until(
        EC.visibility_of_element_located((AppiumBy.XPATH, "//android.widget.TextView[@text='PRODUCTS']"))
    )
    assert products_header.is_displayed(), "Không vào được màn hình PRODUCTS sau khi thao tác bàn phím."


def test_checkout_keyboard_navigation_and_back_key(driver):
    """
    TC02 (Positive): Nhập thông tin CHECKOUT bằng TAB, ẩn bàn phím bằng hide_keyboard()
    và quay lại màn hình trước bằng phím cứng AndroidKey.BACK.
    """
    wait = WebDriverWait(driver, 15)
    navigate_to_checkout_info(driver, wait)

    # Điền First Name -> TAB -> Last Name -> TAB -> Zip Code
    first_name = wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-First Name"))
    )
    first_name.click()
    first_name.send_keys("Linh")

    driver.press_keycode(AndroidKey.TAB)
    last_name = wait.until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Last Name"))
    )
    last_name.send_keys("Vu")

    driver.press_keycode(AndroidKey.TAB)
    zip_code = wait.until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Zip/Postal Code"))
    )
    zip_code.send_keys("100000")

    # Ẩn bàn phím ảo để tránh che khuất nút CONTINUE ở cạnh dưới màn hình
    if driver.is_keyboard_shown():
        driver.hide_keyboard()

    wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-CONTINUE"))
    ).click()

    # Xác nhận đã sang màn hình CHECKOUT: OVERVIEW
    overview_title = wait.until(
        EC.visibility_of_element_located(
            (AppiumBy.XPATH, "//android.widget.TextView[@text='CHECKOUT: OVERVIEW']")
        )
    )
    assert overview_title.is_displayed(), "Không chuyển sang được màn hình CHECKOUT: OVERVIEW."

    # Nhấn phím cứng BACK của thiết bị Android để quay lại màn hình CHECKOUT: INFORMATION
    driver.press_keycode(AndroidKey.BACK)
    info_title = wait.until(
        EC.visibility_of_element_located(
            (AppiumBy.XPATH, "//android.widget.TextView[@text='CHECKOUT: INFORMATION']")
        )
    )
    assert info_title.is_displayed(), "Phím AndroidKey.BACK không quay lại màn hình CHECKOUT: INFORMATION."


def test_negative_checkout_empty_with_enter_and_back(driver):
    """
    TC03 (Negative - Thao tác sai): Bỏ trống form CHECKOUT, nhấn ENTER / CONTINUE
    để kiểm tra thông báo lỗi và thoát về giỏ hàng bằng AndroidKey.BACK.
    """
    wait = WebDriverWait(driver, 15)
    navigate_to_checkout_info(driver, wait)

    first_name = wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-First Name"))
    )
    first_name.click()
    # Cố tình không nhập dữ liệu, nhấn phím ENTER
    driver.press_keycode(AndroidKey.ENTER)

    if driver.is_keyboard_shown():
        driver.hide_keyboard()

    wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-CONTINUE"))
    ).click()

    # Kiểm tra thông báo lỗi bắt buộc nhập First Name
    error_msg = wait.until(
        EC.visibility_of_element_located(
            (AppiumBy.XPATH, "//android.widget.TextView[@text='First Name is required']")
        )
    )
    assert error_msg.is_displayed(), "Không hiển thị thông báo lỗi khi bỏ trống thông tin Checkout."

    # Nhấn phím cứng BACK để thoát màn hình Checkout về lại giỏ hàng YOUR CART
    driver.press_keycode(AndroidKey.BACK)
    cart_title = wait.until(
        EC.visibility_of_element_located((AppiumBy.XPATH, "//android.widget.TextView[@text='YOUR CART']"))
    )
    assert cart_title.is_displayed(), "Phím AndroidKey.BACK không đưa người dùng về lại màn hình YOUR CART."