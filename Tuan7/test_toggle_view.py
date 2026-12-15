import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException


@pytest.fixture(scope="function")
def driver():
    # Thiết lập cấu hình cho Android UiAutomator2
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.app_package = "com.swaglabsmobileapp"
    options.app_activity = ".MainActivity"
    options.no_reset = False  # Khởi động mới hoàn toàn trước mỗi test case

    # Kết nối tới Appium Server (Không dùng implicitly_wait để áp dụng 100% Explicit Wait)
    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    yield driver
    driver.quit()


def create_wait(driver, timeout=15):
    """
    Khởi tạo WebDriverWait bỏ qua StaleElementReferenceException và IndexError
    khi giao diện đang xóa phần tử cũ để vẽ lại chế độ Lưới/Danh sách.
    """
    return WebDriverWait(
        driver,
        timeout,
        ignored_exceptions=(StaleElementReferenceException, IndexError),
    )


def login_to_products(driver, wait):
    """Hàm phụ trợ: Đăng nhập bằng Explicit Wait để vào màn hình PRODUCTS"""
    username_input = wait.until(
        EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Username"))
    )
    username_input.clear()
    username_input.send_keys("standard_user")

    password_input = wait.until(
        EC.presence_of_element_located(
            (AppiumBy.XPATH, "//android.widget.EditText[@content-desc='test-Password']")
        )
    )
    password_input.clear()
    password_input.send_keys("secret_sauce")

    login_btn = wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-LOGIN"))
    )
    login_btn.click()


def test_toggle_grid_to_list_view(driver):
    """
    TC01 (Positive): Kiểm thử đổi chế độ từ Lưới (Grid) sang Danh sách (List).
    Sử dụng: EC.presence_of_all_elements_located, find_elements, size, location, XPATH, ACCESSIBILITY_ID.
    """
    wait = create_wait(driver, 15)
    login_to_products(driver, wait)

    # 1. Chờ tất cả các phần tử sản phẩm xuất hiện bằng EC.presence_of_all_elements_located và AppiumBy.XPATH
    items_xpath = "//android.view.ViewGroup[@content-desc='test-Item']"
    grid_items = wait.until(
        EC.presence_of_all_elements_located((AppiumBy.XPATH, items_xpath))
    )
    assert len(grid_items) >= 2, "Cần ít nhất 2 sản phẩm hiển thị để kiểm tra bố cục."

    # Lấy location và size của 2 sản phẩm đầu tiên ở chế độ Lưới (Grid - mặc định)
    grid_item1_loc = grid_items[0].location
    grid_item2_loc = grid_items[1].location
    grid_item1_size = grid_items[0].size

    print(f"\n[GRID VIEW] SP1 - Location: {grid_item1_loc}, Size: {grid_item1_size}")
    print(f"[GRID VIEW] SP2 - Location: {grid_item2_loc}")

    assert grid_item1_loc["y"] == grid_item2_loc["y"], "Lỗi: Ở chế độ Lưới, 2 sản phẩm đầu phải nằm cùng hàng ngang (cùng y)."
    assert grid_item1_loc["x"] < grid_item2_loc["x"], "Lỗi: Ở chế độ Lưới, SP1 phải nằm bên trái SP2 (x1 < x2)."

    # 2. Tìm nút Toggle bằng AppiumBy.ACCESSIBILITY_ID và bấm chuyển sang chế độ Danh sách (List)
    toggle_btn = wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-Toggle"))
    )
    toggle_btn.click()

    # 3. Chờ tường minh cho tới khi bố cục cập nhật xong sang Danh sách (x1 == x2 và y2 > y1)
    def is_list_layout(d):
        items = d.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Item")
        return len(items) >= 2 and items[0].location["y"] != items[1].location["y"]

    wait.until(is_list_layout)

    # Dùng find_elements lấy lại danh sách sản phẩm sau khi đổi sang chế độ Danh sách
    list_items = driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Item")
    list_item1_loc = list_items[0].location
    list_item2_loc = list_items[1].location
    list_item1_size = list_items[0].size

    print(f"[LIST VIEW] SP1 - Location: {list_item1_loc}, Size: {list_item1_size}")
    print(f"[LIST VIEW] SP2 - Location: {list_item2_loc}")

    # 4. Kiểm tra kết quả ở chế độ Danh sách
    assert list_item1_loc["x"] == list_item2_loc["x"], "Lỗi: Ở chế độ Danh sách, 2 sản phẩm phải thẳng cột dọc (cùng x)."
    assert list_item2_loc["y"] > list_item1_loc["y"], "Lỗi: Ở chế độ Danh sách, SP2 phải nằm dưới SP1 (y2 > y1)."
    assert list_item1_size != grid_item1_size, "Lỗi: Kích thước (size) của thẻ sản phẩm phải thay đổi khi đổi chế độ xem."


def test_toggle_back_to_grid_view(driver):
    """
    TC02 (Positive): Bấm nút Toggle 2 lần (Lưới -> Danh sách -> Lưới) và kiểm tra khôi phục bố cục.
    """
    wait = create_wait(driver, 15)
    login_to_products(driver, wait)

    # Chờ danh sách sản phẩm hiện ra ở chế độ Lưới ban đầu
    initial_items = wait.until(
        EC.presence_of_all_elements_located((AppiumBy.ACCESSIBILITY_ID, "test-Item"))
    )
    initial_width = initial_items[0].size["width"]

    # Lần 1: Bấm Toggle sang Danh sách
    toggle_btn = wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-Toggle"))
    )
    toggle_btn.click()

    # Chờ đến khi chuyển sang xếp dọc (bỏ qua StaleElementReferenceException nếu DOM đang vẽ lại)
    def is_switched_to_list(d):
        items = d.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Item")
        return len(items) >= 2 and items[0].location["x"] == items[1].location["x"]

    wait.until(is_switched_to_list)

    # Lần 2: Bấm Toggle bằng XPath để quay lại chế độ Lưới
    toggle_btn_xpath = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='test-Toggle']")
        )
    )
    toggle_btn_xpath.click()

    # Chờ đến khi 2 sản phẩm quay lại nằm ngang hàng (cùng y)
    def is_switched_to_grid(d):
        items = d.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Item")
        return len(items) >= 2 and items[0].location["y"] == items[1].location["y"]

    wait.until(is_switched_to_grid)

    # Kiểm tra lại bằng find_elements, location và size
    final_items = driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Item")
    final_loc1 = final_items[0].location
    final_loc2 = final_items[1].location
    final_width = final_items[0].size["width"]

    print(f"\n[BACK TO GRID] SP1 - Location: {final_loc1}, Width: {final_width}")
    print(f"[BACK TO GRID] SP2 - Location: {final_loc2}")

    assert final_loc1["y"] == final_loc2["y"], "Chưa khôi phục về hàng ngang của chế độ Lưới."
    assert final_loc1["x"] < final_loc2["x"], "Thứ tự ngang của 2 sản phẩm không đúng."
    assert final_width == initial_width, "Chiều rộng (width) của sản phẩm không khớp với chế độ Lưới ban đầu."


def test_negative_toggle_unavailable_on_failed_login(driver):
    """
    TC03 (Negative - Nhập sai / Thao tác sai):
    Đăng nhập sai mật khẩu -> Kiểm tra không thể tìm/bấm nút Toggle đổi chế độ xem.
    """
    wait = create_wait(driver, 10)

    # Nhập sai mật khẩu
    wait.until(
        EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Username"))
    ).send_keys("standard_user")
    wait.until(
        EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Password"))
    ).send_keys("wrong_password_123")
    wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-LOGIN"))
    ).click()

    # Chờ thông báo lỗi xuất hiện bằng XPath
    error_box = wait.until(
        EC.presence_of_element_located(
            (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='test-Error message']")
        )
    )
    assert error_box.is_displayed(), "Phải hiển thị thông báo lỗi khi nhập sai mật khẩu."

    # Cố tình chờ và tìm nút Toggle trong 3 giây -> Phải văng lỗi TimeoutException vì chưa vào màn PRODUCTS
    short_wait = create_wait(driver, 3)
    with pytest.raises(TimeoutException):
        short_wait.until(
            EC.presence_of_all_elements_located((AppiumBy.ACCESSIBILITY_ID, "test-Toggle"))
        )

    # Kiểm tra danh sách nút Toggle bằng find_elements phải trả về rỗng
    toggle_elements = driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Toggle")
    assert len(toggle_elements) == 0, "Lỗi: Nút Toggle không được phép tồn tại ở màn hình Login."