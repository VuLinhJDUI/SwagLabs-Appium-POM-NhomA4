# KỊCH BẢN KIỂM THỬ TUẦN 10 - NHÓM APP 4 (A4)

**Chức năng:** Chạy cùng bộ test trên 2 máy ảo Android (AVD) khác cấu hình  
**Màn hình:** Swag Labs (Android) – 2 AVD khác API level & kích thước màn hình

## TC01: Khởi tạo phiên Appium theo tham số AVD và kiểm thử Đăng nhập đa cấu hình (Positive)

- **Dữ liệu đầu vào:**
  - Cấu hình 1: `udid="emulator-5554"`, `avd="Pixel_7_API_33"`, `platformVersion="13"`
  - Cấu hình 2: `udid="emulator-5556"`, `avd="Pixel_4_API_30"`, `platformVersion="11"`
  - Tài khoản: `standard_user` / `secret_sauce`
- **Các bước thực hiện:**
  1. Dùng `@pytest.fixture(params=...)` lần lượt truyền cấu hình của từng AVD vào `UiAutomator2Options` (`udid`, `avd`, `platformVersion`).
  2. Kết nối tới Appium Server qua `webdriver.Remote("http://127.0.0.1:4723", options=options)`.
  3. Ghi nhận kích thước màn hình (`driver.get_window_size()`) và phiên bản hệ điều hành thực tế.
  4. Nhập tài khoản hợp lệ và bấm `test-LOGIN`.
- **Kết quả mong đợi:** Cả 2 máy ảo đều khởi tạo đúng phiên làm việc theo `udid` chỉ định và đăng nhập thành công vào màn hình `PRODUCTS`.

## TC02: Kiểm tra khả năng hiển thị và tương thích bố cục danh sách sản phẩm trên 2 kích thước màn hình (Positive)

- **Các bước thực hiện:**
  1. Trên màn hình `PRODUCTS` của từng máy ảo, lấy danh sách thẻ sản phẩm (`test-Item`) và nút `test-ADD TO CART`.
  2. Kiểm tra tọa độ (`location`) và kích thước (`size`) của thẻ sản phẩm đầu tiên nằm gọn trong chiều rộng màn hình của từng AVD.
  3. Bấm thêm 1 sản phẩm vào giỏ hàng và kiểm tra huy hiệu số lượng trên biểu tượng giỏ hàng (`test-Cart`).
- **Kết quả mong đợi:** Giao diện không bị tràn viền trên cả 2 kích thước màn hình; thao tác thêm giỏ hàng hoạt động đồng nhất trên cả 2 API level.

## TC03: Xử lý ngoại lệ khi truyền sai UDID thiết bị không tồn tại (Negative)

- **Các bước thực hiện:**
  1. Khởi tạo `UiAutomator2Options` với `udid="emulator-9999"` (mã thiết bị không có trong danh sách `adb devices`).
  2. Gọi `webdriver.Remote("http://127.0.0.1:4723", options=options)`.
- **Kết quả mong đợi:** Hệ thống bắt được ngoại lệ `WebDriverException` từ Appium Server và báo lỗi không tìm thấy thiết bị thay vì treo tiến trình kiểm thử.
