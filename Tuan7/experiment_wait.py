import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture(scope="function")
def driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.app_package = "com.swaglabsmobileapp"
    options.app_activity = ".MainActivity"
    options.no_reset = False

    # Tắt toàn bộ cơ chế chờ ngầm định (implicitly_wait = 0)
    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    yield driver
    driver.quit()


def test_1_without_wait(driver):
    """
    THÍ NGHIỆM 1: KHÔNG DÙNG LỆNH CHỜ
    Bấm LOGIN xong lập tức tìm ngay màn hình PRODUCTS -> Sẽ bị lỗi NoSuchElementException
    """
    # Chờ màn hình login hiện ra lần đầu để bắt đầu thí nghiệm
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Username"))
    ).send_keys("standard_user")
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-Password").send_keys("secret_sauce")
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-LOGIN").click()

    # KHÔNG CHỜ: Tìm ngay lập tức nút Toggle ở màn hình PRODUCTS sau khi vừa bấm LOGIN
    toggle_btn = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-Toggle")
    assert toggle_btn.is_displayed()


def test_2_with_explicit_wait(driver):
    """
    THÍ NGHIỆM 2: DÙNG CHỜ TƯỜNG MINH (EXPLICIT WAIT)
    Bấm LOGIN xong dùng WebDriverWait chờ màn hình PRODUCTS render xong -> Chạy PASSED ổn định
    """
    wait = WebDriverWait(driver, 15)
    wait.until(
        EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Username"))
    ).send_keys("standard_user")
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-Password").send_keys("secret_sauce")
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-LOGIN").click()

    # CÓ CHỜ TƯỜNG MINH: Đợi nút Toggle xuất hiện rồi mới kiểm tra
    toggle_btn = wait.until(
        EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Toggle"))
    )
    assert toggle_btn.is_displayed()