import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy

@pytest.fixture(scope="function")
def driver():
    # Khởi tạo tùy chọn thiết bị cho Android UiAutomator2
    options = UiAutomator2Options()
    options.platform_name = 'Android'
    options.automation_name = 'UiAutomator2'
    options.app_package = 'com.swaglabsmobileapp'
    options.app_activity = '.MainActivity'
    options.no_reset = False # Giữ trạng thái app, không cài lại từ đầu
    
    # Kết nối đến Appium Server đang chạy ở localhost
    driver = webdriver.Remote('http://127.0.0.1:4723', options=options)
    driver.implicitly_wait(10) # Chờ ngầm định tối đa 10s cho các phần tử
    yield driver
    driver.quit()

def test_login_success(driver):
    # 1. Tìm và nhập username hợp lệ
    username_field = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-Username")
    username_field.clear()
    username_field.send_keys("standard_user")
    
    # 2. Tìm và nhập password
    password_field = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-Password")
    password_field.clear()
    password_field.send_keys("secret_sauce")
    
    # 3. Tìm và bấm nút LOGIN
    login_button = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-LOGIN")
    login_button.click()
    
    # 4. Kiểm tra (Assert) xem đã đăng nhập thành công và vào màn hình PRODUCTS chưa
    products_title = driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='PRODUCTS']")
    assert products_title.is_displayed(), "Đăng nhập thành công nhưng không tìm thấy tiêu đề PRODUCTS."

def test_login_fail_wrong_password(driver):
    # Nhập đúng user nhưng sai mật khẩu
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-Username").send_keys("standard_user")
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-Password").send_keys("wrong_password")
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-LOGIN").click()
    
    # Kiểm tra xem app có hiển thị thông báo lỗi không
    error_message = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-Error message")
    assert error_message.is_displayed(), "Không hiển thị thông báo lỗi khi nhập sai mật khẩu."

def test_login_fail_empty_username(driver):
    # Cố tình để trống username
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-Username").clear()
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-Password").send_keys("secret_sauce")
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-LOGIN").click()
    
    # Kiểm tra xem app có hiển thị thông báo lỗi bắt buộc nhập không
    error_message = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-Error message")
    assert error_message.is_displayed(), "Không hiển thị thông báo lỗi khi để trống username."