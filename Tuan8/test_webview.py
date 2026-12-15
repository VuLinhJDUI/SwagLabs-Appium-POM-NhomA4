import time
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture(scope="module")
def driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.app_package = "com.swaglabsmobileapp"
    options.app_activity = ".MainActivity"
    options.app_wait_activity = "*"
    options.adb_exec_timeout = 60000
    options.no_reset = False
    options.set_capability("appium:ensureWebviewsHavePages", True)
    options.set_capability("appium:webviewConnectTimeout", 45000)
    options.set_capability("appium:recreateChromeDriverSessions", True)

    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    yield driver
    driver.quit()


def ensure_webview_selection(driver, wait):
    """Đưa ứng dụng về trạng thái màn hình WEBVIEW SELECTION sạch trước mỗi test case"""
    if driver.current_context != "NATIVE_APP":
        driver.switch_to.context("NATIVE_APP")

    # Chờ ứng dụng thoát màn hình splash và tải xong một trong các màn hình chức năng
    wait.until(
        lambda d: (
            len(d.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Username")) > 0
            or len(d.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-enter a https url here...")) > 0
            or len(d.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Menu")) > 0
        )
    )

    # Nếu đang ở sẵn màn hình nhập URL thì không cần điều hướng lại
    if driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-enter a https url here..."):
        return

    # Nếu đang ở màn hình Đăng nhập thì thực hiện đăng nhập
    if driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Username"):
        wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Username"))
        ).send_keys("standard_user")
        wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Password"))
        ).send_keys("secret_sauce")
        wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-LOGIN"))
        ).click()
        wait.until(
            EC.visibility_of_element_located((AppiumBy.XPATH, "//android.widget.TextView[@text='PRODUCTS']"))
        )
    else:
        # Nếu đang mở sẵn một trang web trong WebView, chuyển qua ALL ITEMS để reset route
        wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-Menu"))
        ).click()
        wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-ALL ITEMS"))
        ).click()
        wait.until(
            EC.visibility_of_element_located((AppiumBy.XPATH, "//android.widget.TextView[@text='PRODUCTS']"))
        )

    # Mở Menu -> WEBVIEW
    wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-Menu"))
    ).click()
    wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-WEBVIEW"))
    ).click()
    wait.until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-enter a https url here..."))
    )


def enter_url_and_go(driver, wait, url_text, expect_webview=True):
    """Nhập URL, ẩn bàn phím và bấm GO TO SITE"""
    url_input = wait.until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-enter a https url here..."))
    )
    url_input.click()
    url_input.clear()
    url_input.send_keys(url_text)

    if url_input.text != url_text:
        url_input.clear()
        url_input.send_keys(url_text)

    if driver.is_keyboard_shown():
        driver.hide_keyboard()
        time.sleep(0.5)

    wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-GO TO SITE"))
    ).click()

    if expect_webview:
        try:
            WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((AppiumBy.CLASS_NAME, "android.webkit.WebView"))
            )
        except TimeoutException:
            wait.until(
                EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-GO TO SITE"))
            ).click()


def switch_to_webview_safely(driver, wait):
    """Chờ ngữ cảnh WEBVIEW và kết nối Chromedriver an toàn"""
    wait.until(lambda d: len(d.contexts) > 1)
    time.sleep(1.0)
    webview_context = [ctx for ctx in driver.contexts if "WEBVIEW" in ctx][0]

    for attempt in range(3):
        try:
            driver.switch_to.context(webview_context)
            return webview_context
        except WebDriverException:
            if attempt == 2:
                raise
            time.sleep(1.5)


def test_webview_switch_context_title_and_url(driver):
    """
    TC01 (Positive): Mở URL trong WebView, chuyển ngữ cảnh từ NATIVE_APP sang WEBVIEW,
    kiểm tra contexts, current_context, switch_to.context, title và current_url.
    """
    wait = WebDriverWait(driver, 45)
    ensure_webview_selection(driver, wait)

    assert driver.current_context == "NATIVE_APP", f"Ngữ cảnh ban đầu phải là NATIVE_APP, thực tế: {driver.current_context}"
    print(f"\n[INFO] Ngữ cảnh ban đầu: {driver.current_context}")

    enter_url_and_go(driver, wait, "https://www.example.com", expect_webview=True)

    try:
        webview_context = switch_to_webview_safely(driver, wait)
        print(f"[INFO] Danh sách contexts hiện có: {driver.contexts}")
        assert driver.current_context == webview_context, "Chuyển sang ngữ cảnh WEBVIEW thất bại."
        print(f"[INFO] Đã chuyển sang ngữ cảnh: {driver.current_context}")

        wait.until(lambda d: "Example Domain" in d.title)
        page_title = driver.title
        page_url = driver.current_url
        print(f"[INFO] Tiêu đề trang (title): {page_title}")
        print(f"[INFO] Đường dẫn (current_url): {page_url}")

        assert page_title == "Example Domain", f"Sai tiêu đề trang: {page_title}"
        assert "example.com" in page_url, f"Sai URL trang: {page_url}"
    finally:
        driver.switch_to.context("NATIVE_APP")

    assert driver.current_context == "NATIVE_APP", "Không quay về được ngữ cảnh NATIVE_APP."


def test_webview_interact_with_link_text(driver):
    """
    TC02 (Positive): Tương tác với liên kết trên trang web trong WebView bằng By.LINK_TEXT.
    """
    wait = WebDriverWait(driver, 45)
    ensure_webview_selection(driver, wait)

    enter_url_and_go(driver, wait, "https://www.example.com", expect_webview=True)

    try:
        switch_to_webview_safely(driver, wait)
        wait.until(lambda d: "Example Domain" in d.title)

        link_text = "Learn more" if driver.find_elements(By.LINK_TEXT, "Learn more") else "More information..."
        target_link = wait.until(
            EC.element_to_be_clickable((By.LINK_TEXT, link_text))
        )
        assert target_link.is_displayed(), f"Không tìm thấy liên kết '{link_text}' trong WebView."
        target_link.click()

        wait.until(lambda d: "iana.org" in d.current_url)
        print(f"\n[INFO] URL sau khi bấm Link Text ({link_text}): {driver.current_url}")
        print(f"[INFO] Title trang mới: {driver.title}")
        assert "iana.org" in driver.current_url, "Không điều hướng sang trang đích sau khi bấm link."
    finally:
        driver.switch_to.context("NATIVE_APP")


def test_negative_webview_invalid_url(driver):
    """
    TC03 (Negative - Nhập sai): Nhập URL thiếu giao thức https:// -> Kiểm tra cảnh báo lỗi
    và xác nhận không sinh ra ngữ cảnh WEBVIEW.
    """
    wait = WebDriverWait(driver, 45)
    ensure_webview_selection(driver, wait)

    enter_url_and_go(driver, wait, "invalid-url-test", expect_webview=False)

    error_message = wait.until(
        EC.visibility_of_element_located(
            (AppiumBy.XPATH, "//android.widget.TextView[contains(@text, 'Please provide a correct https url')]")
        )
    )
    assert error_message.is_displayed(), "Không hiển thị thông báo lỗi khi nhập sai định dạng URL."
    assert driver.contexts == ["NATIVE_APP"], f"Lỗi: Không được tạo ngữ cảnh WEBVIEW khi URL sai ({driver.contexts})."