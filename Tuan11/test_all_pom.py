from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.menu_page import MenuPage


def test_01_login_success(driver):
    """Chức năng Đăng nhập (T5-T6): Đăng nhập hợp lệ với standard_user."""
    login_page = LoginPage(driver)
    products_page = ProductsPage(driver)

    assert login_page.is_on_login_page()
    login_page.login("standard_user", "secret_sauce")
    assert products_page.is_loaded()


def test_02_login_locked_out_negative(driver):
    """Chức năng 1 (T6/T9 - Negative): Kiểm tra thông báo lỗi với tài khoản bị khóa."""
    login_page = LoginPage(driver)

    login_page.login("locked_out_user", "secret_sauce")
    error_text = login_page.get_error_message()
    assert "locked out" in error_text.lower()


def test_03_products_sort_and_scroll(driver):
    """Chức năng 2 (T6/T8/T11): Sắp xếp sản phẩm và cuộn danh sách dài bằng mobile: scrollGesture."""
    login_page = LoginPage(driver)
    products_page = ProductsPage(driver)

    login_page.login("standard_user", "secret_sauce")
    assert products_page.is_loaded()

    products_page.sort_price_low_to_high()
    assert products_page.scroll_to_footer()


def test_04_cart_add_and_remove(driver):
    """Chức năng 3 (T7): Thêm sản phẩm vào giỏ, kiểm tra badge và xóa khỏi giỏ hàng."""
    login_page = LoginPage(driver)
    products_page = ProductsPage(driver)
    cart_page = CartPage(driver)

    login_page.login("standard_user", "secret_sauce")
    products_page.add_first_product_to_cart()
    assert products_page.get_cart_badge_count() == 1

    products_page.open_cart()
    assert cart_page.is_loaded()
    assert cart_page.get_item_count() == 1

    cart_page.remove_first_item()
    assert cart_page.get_item_count() == 0


def test_05_checkout_end_to_end(driver):
    """Chức năng 4 (T7): Quy trình đặt hàng hoàn chỉnh (Cart -> Info -> Overview -> Complete)."""
    login_page = LoginPage(driver)
    products_page = ProductsPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    login_page.login("standard_user", "secret_sauce")
    products_page.add_first_product_to_cart()
    products_page.open_cart()
    cart_page.proceed_to_checkout()

    assert checkout_page.is_info_page_loaded()
    checkout_page.fill_customer_info("Linh", "Vu Ngoc", "100000")
    checkout_page.continue_to_overview()
    checkout_page.finish_order()

    assert checkout_page.is_order_complete()
    assert "THANK YOU" in checkout_page.get_complete_message().upper()


def test_06_checkout_missing_info_negative(driver):
    """Chức năng 4 (T9 - Negative): Bỏ trống thông tin giao hàng khi Checkout."""
    login_page = LoginPage(driver)
    products_page = ProductsPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    login_page.login("standard_user", "secret_sauce")
    products_page.add_first_product_to_cart()
    products_page.open_cart()
    cart_page.proceed_to_checkout()

    checkout_page.fill_customer_info("", "Vu Ngoc", "100000")
    checkout_page.continue_to_overview()
    assert "First Name is required" in checkout_page.get_error_message()


def test_07_menu_reset_and_logout(driver):
    """Chức năng 5 (T8): Reset App State xóa giỏ hàng và Đăng xuất khỏi hệ thống."""
    login_page = LoginPage(driver)
    products_page = ProductsPage(driver)
    menu_page = MenuPage(driver)

    login_page.login("standard_user", "secret_sauce")
    products_page.add_first_product_to_cart()
    assert products_page.get_cart_badge_count() == 1

    products_page.open_menu()
    menu_page.reset_app_state()
    assert products_page.get_cart_badge_count() == 0

    products_page.open_menu()
    menu_page.logout()
    assert login_page.is_on_login_page()


def test_08_multi_avd_login_and_layout(multi_avd_driver):
    """Chức năng 6 (T10 - Multi-AVD): Chạy POM trên cả 2 máy ảo Pixel 7 và Pixel 4 API 30."""
    drv, config = multi_avd_driver
    login_page = LoginPage(drv)
    products_page = ProductsPage(drv)

    login_page.login("standard_user", "secret_sauce")
    assert products_page.is_loaded()

    win_size = drv.get_window_size()
    rect = products_page.get_first_product_rect()
    x_pos = rect["location"]["x"]
    width = rect["size"]["width"]

    print(f"[INFO] {config['label']} | Màn hình: {win_size['width']}x{win_size['height']} | SP1: x={x_pos}, w={width}")
    assert x_pos >= 0 and (x_pos + width) <= win_size["width"]
