import subprocess
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Danh sách cấu hình 2 máy ảo AVD khác API level và kích thước màn hình
# Lưu ý: Cập nhật đúng tên AVD và platformVersion khớp với Android Studio trên máy của nhóm
AVD_CONFIGS = [
    pytest.param(
        {
            "udid": "emulator-5554",
            "avd": "Pixel_7",
            "platformVersion": "13",
            "label": "AVD1_Pixel7_API33",
        },
        id="AVD1-Pixel7-API33",
    ),
    pytest.param(
        {
            "udid": "emulator-5556",
            "avd": "Pixel_4_API_30",
            "platformVersion": "11",
            "label": "AVD2_Pixel4_API30",
        },
        id="AVD2-Pixel4-API30",
    ),
]


def get_connected_udids():
    """Lấy danh sách UDID đang kết nối thông qua lệnh adb devices"""
    output = subprocess.check_output(["adb", "devices"], text=True)
    udids = []
    for line in output.splitlines()[1:]:
        parts = line.strip().split()
        if len(parts) == 2 and parts[1] == "device":
            udids.append(parts[0])
    return udids


@pytest.fixture(scope="module", params=AVD_CONFIGS)
def driver(request):
    config = request.param
    connected = get_connected_udids()
    if config["udid"] not in connected:
        pytest.skip(f"Bỏ qua {config['label']}: Thiết bị {config['udid']} chưa bật trong adb devices ({connected}).")

    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.udid = config["udid"]
    options.avd = config["avd"]
    options.platform_version = config["platformVersion"]
    options.app_package = "com.swaglabsmobileapp"
    options.app_activity = ".MainActivity"
    options.app_wait_activity = "*"
    options.adb_exec_timeout = 60000
    options.no_reset = False

    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    driver.avd_config = config
    yield driver
    driver.quit()


def test_login_across_different_avds(driver):
    """
    TC01 (Positive): Chạy kiểm thử đăng nhập trên từng cấu hình AVD (khác API level & kích thước).
    """
    wait = WebDriverWait(driver, 30)
    cfg = driver.avd_config
    win_size = driver.get_window_size()
    print(
        f"\n[INFO] Đang chạy trên {cfg['label']} | UDID: {cfg['udid']} "
        f"| Android {cfg['platformVersion']} | Màn hình: {win_size['width']}x{win_size['height']}"
    )

    username_input = wait.until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Username"))
    )
    username_input.clear()
    username_input.send_keys("standard_user")

    password_input = wait.until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Password"))
    )
    password_input.clear()
    password_input.send_keys("secret_sauce")

    wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-LOGIN"))
    ).click()

    products_header = wait.until(
        EC.visibility_of_element_located((AppiumBy.XPATH, "//android.widget.TextView[@text='PRODUCTS']"))
    )
    assert products_header.is_displayed(), f"Đăng nhập thất bại trên {cfg['label']}."


def test_layout_compatibility_and_cart_across_avds(driver):
    """
    TC02 (Positive): Kiểm tra tọa độ hiển thị sản phẩm không tràn viền và thao tác giỏ hàng
    trên cả 2 kích thước màn hình AVD.
    """
    wait = WebDriverWait(driver, 30)
    cfg = driver.avd_config
    win_size = driver.get_window_size()

    items = wait.until(
        EC.presence_of_all_elements_located((AppiumBy.ACCESSIBILITY_ID, "test-Item"))
    )
    first_item = items[0]
    loc = first_item.location
    size = first_item.size
    print(f"[INFO] {cfg['label']} - Vị trí thẻ SP1: {loc}, Kích thước: {size}")

    assert loc["x"] >= 0 and (loc["x"] + size["width"]) <= win_size["width"], (
        f"Giao diện thẻ sản phẩm bị tràn chiều ngang màn hình trên {cfg['label']}."
    )

    add_btns = wait.until(
        EC.presence_of_all_elements_located((AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART"))
    )
    add_btns[0].click()

    badge = wait.until(
        EC.visibility_of_element_located((AppiumBy.XPATH, "//android.widget.TextView[@text='1']"))
    )
    assert badge.is_displayed(), f"Không cập nhật số lượng giỏ hàng trên {cfg['label']}."


def test_negative_invalid_avd_udid():
    """
    TC03 (Negative): Truyền sai UDID thiết bị không tồn tại -> Kiểm tra Appium báo lỗi kết nối.
    """
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.udid = "emulator-9999"
    options.app_package = "com.swaglabsmobileapp"
    options.app_activity = ".MainActivity"

    with pytest.raises(WebDriverException) as exc_info:
        bad_driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
        bad_driver.quit()

    assert "emulator-9999" in str(exc_info.value) or "device" in str(exc_info.value).lower()