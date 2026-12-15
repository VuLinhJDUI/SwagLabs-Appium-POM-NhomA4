# KỊCH BẢN KIỂM THỬ TUẦN 9 - NHÓM APP 4 (A4)
**Chức năng:** Bàn phím ảo & Phím thiết bị (Virtual Keyboard & Hardware Keys)  
**Màn hình:** Swag Labs (Android) – Đăng nhập & CHECKOUT  

## TC01: Kiểm tra bàn phím ảo và điều hướng phím TAB, ENTER tại màn hình Đăng nhập (Positive)
- **Các bước thực hiện:**
  1. Mở màn hình Đăng nhập của Swag Labs, bấm vào ô `test-Username` để kích hoạt bàn phím ảo.
  2. Kiểm tra trạng thái bàn phím ảo bằng `is_keyboard_shown()`, gọi `hide_keyboard()` để ẩn bàn phím và kiểm tra lại trạng thái đã ẩn.
  3. Bấm lại vào ô `test-Username`, nhập `standard_user` bằng `send_keys()`.
  4. Gửi phím thiết bị `press_keycode(AndroidKey.TAB)` để chuyển con trỏ xuống ô mật khẩu, nhập `secret_sauce`.
  5. Gửi phím `press_keycode(AndroidKey.ENTER)` (và xác nhận đăng nhập) để vào màn hình `PRODUCTS`.
- **Kết quả mong đợi:** Bàn phím ảo ẩn/hiện đúng trạng thái; phím `TAB` chuyển đúng trường nhập liệu; đăng nhập thành công vào màn hình `PRODUCTS`.

## TC02: Nhập liệu trên màn hình CHECKOUT bằng TAB, ẩn bàn phím và dùng phím BACK hệ thống (Positive)
- **Các bước thực hiện:**
  1. Đăng nhập thành công, thêm 1 sản phẩm vào giỏ hàng, vào giỏ hàng và bấm `CHECKOUT` để mở màn hình `CHECKOUT: INFORMATION`.
  2. Bấm vào ô `test-First Name`, nhập `"Linh"`, dùng `press_keycode(AndroidKey.TAB)` chuyển sang `test-Last Name` nhập `"Vu"`, dùng tiếp `AndroidKey.TAB` sang `test-Zip/Postal Code` nhập `"100000"`.
  3. Gọi `hide_keyboard()` để bàn phím ảo không che khuất nút `CONTINUE` phía dưới, sau đó bấm `test-CONTINUE` sang màn hình `CHECKOUT: OVERVIEW`.
  4. Gửi phím cứng quay lại bằng `press_keycode(AndroidKey.BACK)`.
- **Kết quả mong đợi:** Điền đủ thông tin checkout và chuyển sang trang `CHECKOUT: OVERVIEW`; sau khi nhấn `AndroidKey.BACK`, ứng dụng quay trở lại màn hình trước đó (`CHECKOUT: INFORMATION`).

## TC03: Thao tác sai – Bỏ trống thông tin CHECKOUT, nhấn ENTER và thoát bằng phím BACK (Negative)
- **Các bước thực hiện:**
  1. Đi tới màn hình `CHECKOUT: INFORMATION` nhưng cố tình để trống toàn bộ các ô nhập liệu.
  2. Gửi phím `press_keycode(AndroidKey.ENTER)` và bấm `test-CONTINUE`.
  3. Kiểm tra thông báo lỗi bắt buộc nhập xuất hiện trên màn hình.
  4. Nhấn phím cứng `press_keycode(AndroidKey.BACK)` để thoát khỏi màn hình lỗi.
- **Kết quả mong đợi:** Hệ thống chặn chuyển trang và hiển thị cảnh báo `"First Name is required"`; phím `AndroidKey.BACK` đưa người dùng quay lại màn hình `YOUR CART`.