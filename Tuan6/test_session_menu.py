import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy

@pytest.fixture(scope="function")
def driver():
    # 1. UiAutomator2Options: Thiết lập Capabilities cho Android (Yêu cầu chức năng A4)
    options = UiAutomator2Options()
    options.platform_name = 'Android'
    options.automation_name = 'UiAutomator2'
    options.app_package = 'com.swaglabsmobileapp'
    options.app_activity = '.MainActivity'
    options.no_reset = False # Buộc app khởi động lại sạch sẽ để demo
    
    print("\n[INFO] Đang kết nối tới Appium Server...")
    # 2. webdriver.Remote: Khởi tạo kết nối tới server
    driver = webdriver.Remote('http://127.0.0.1:4723', options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

def test_session_and_menu(driver):
    # 3. Lấy và kiểm tra session_id
    current_session = driver.session_id
    print(f"\n[INFO] Session ID của phiên làm việc: {current_session}")
    assert current_session is not None, "Lỗi: session_id bị rỗng, chưa tạo được phiên làm việc."
    
    # 4. Kiểm tra cấu hình thực tế (capabilities)
    caps = driver.capabilities
    actual_package = caps.get('appPackage')
    print(f"[INFO] Tên thiết bị (UDID): {caps.get('deviceUDID', 'N/A')}")
    print(f"[INFO] Gói ứng dụng đang chạy: {actual_package}")
    assert actual_package == 'com.swaglabsmobileapp', f"Sai app package: {actual_package}"

    # 5. Dùng AppiumBy.ACCESSIBILITY_ID để thao tác đăng nhập nhanh
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-Username").send_keys("standard_user")
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-Password").send_keys("secret_sauce")
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-LOGIN").click()
    
    # Mở Menu sau khi đăng nhập thành công
    menu_button = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-Menu")
    menu_button.click()
    print("[INFO] Đã bấm mở Menu thành công.")
    
    # Đợi và kiểm tra mục "ALL ITEMS" bên trong Menu hiển thị ra
    all_items = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-ALL ITEMS")
    assert all_items.is_displayed(), "Không tìm thấy nội dung trong Menu."
    
    # 6. driver.back(): Đóng menu bằng lệnh quay lại/back của hệ thống Android
    print("[INFO] Thực hiện điều hướng: driver.back()...")
    driver.back()
    
    # Kiểm tra xem menu đã thực sự đóng và trả về nút Menu ở màn hình PRODUCTS chưa
    menu_button_after_back = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-Menu")
    assert menu_button_after_back.is_displayed(), "Lỗi: Không đóng được menu sau khi gọi lệnh back."
    print("[INFO] Kịch bản hoàn tất thành công!")