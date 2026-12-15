# KỊCH BẢN KIỂM THỬ (TEST CASES) - TUẦN 8 (NHÓM APP 4)

**Chức năng:** WebView trong ứng dụng (Hybrid App Context Switching)  
**Màn hình:** Swag Labs (Android) – `Menu -> WEBVIEW`

---

## TC01: Truy cập trang web trong WebView, chuyển ngữ cảnh và kiểm tra tiêu đề, đường dẫn (Positive)

- **Mục tiêu:** Kiểm tra khả năng mở một trang web hợp lệ bên trong WebView của ứng dụng Swag Labs, chuyển từ ngữ cảnh `NATIVE_APP` sang `WEBVIEW` và đọc thông tin trang web (`title`, `current_url`).
- **Dữ liệu đầu vào:**
  - Tài khoản đăng nhập: `standard_user` / `secret_sauce`
  - Đường dẫn URL: `https://example.com`
- **Các bước thực hiện:**
  1. Đăng nhập vào ứng dụng Swag Labs, mở thanh `Menu` (`test-Menu`) và chọn mục `WEBVIEW` (`test-WEBVIEW`).
  2. Kiểm tra ngữ cảnh mặc định hiện tại (`driver.current_context`) là `NATIVE_APP`.
  3. Nhập `https://example.com` vào ô nhập URL (`test-enter a https url here...`) và bấm nút `GO TO SITE` (`test-GO TO SITE`).
  4. Dùng `WebDriverWait` kết hợp `lambda` chờ đến khi danh sách `driver.contexts` có nhiều hơn 1 ngữ cảnh (xuất hiện ngữ cảnh `WEBVIEW_com.swaglabsmobileapp`).
  5. Chuyển ngữ cảnh bằng `driver.switch_to.context(...)` sang WebView và xác nhận `driver.current_context` đã đổi thành công.
  6. Kiểm tra tiêu đề trang (`driver.title`) là `"Example Domain"` và đường dẫn (`driver.current_url`) chứa `"example.com"`.
  7. Chuyển ngữ cảnh về lại `NATIVE_APP`.
- **Kết quả mong đợi:** Chuyển đổi qua lại giữa `NATIVE_APP` và `WEBVIEW` thành công; lấy đúng tiêu đề và URL của trang web nhúng.

---

## TC02: Tương tác với liên kết (Link Text) bên trong WebView (Positive)

- **Mục tiêu:** Kiểm tra khả năng tìm và bấm vào liên kết văn bản (`By.LINK_TEXT`) bên trong giao diện web sau khi đã chuyển sang ngữ cảnh `WEBVIEW`.
- **Dữ liệu đầu vào:** Đường dẫn URL `https://example.com`
- **Các bước thực hiện:**
  1. Mở màn hình `Menu -> WEBVIEW`, truy cập `https://example.com` và chuyển ngữ cảnh sang `WEBVIEW`.
  2. Chờ và tìm phần tử liên kết có văn bản `"More information..."` bằng `By.LINK_TEXT`.
  3. Kiểm tra liên kết hiển thị (`is_displayed()`) và thực hiện bấm (`click()`) vào liên kết.
  4. Chờ đường dẫn `driver.current_url` cập nhật sang trang đích (`iana.org`) và kiểm tra `driver.title` mới.
- **Kết quả mong đợi:** Tìm thấy liên kết bằng `By.LINK_TEXT`, điều hướng sang trang mới bên trong WebView thành công.

---

## TC03: Nhập sai định dạng URL (thiếu `https://` hoặc để trống) trong màn hình WebView (Negative)

- **Mục tiêu:** Đảm bảo ứng dụng hiển thị cảnh báo lỗi và không tạo ngữ cảnh `WEBVIEW` khi người dùng nhập URL không hợp lệ.
- **Dữ liệu đầu vào:** Chuỗi URL sai định dạng `"invalid-url-test"` (không bắt đầu bằng `https://`).
- **Các bước thực hiện:**
  1. Đăng nhập và điều hướng tới màn hình `Menu -> WEBVIEW`.
  2. Nhập `"invalid-url-test"` vào ô URL và bấm nút `GO TO SITE`.
  3. Kiểm tra thông báo lỗi trên màn hình (`"Please provide a correct https url"`).
  4. Kiểm tra danh sách `driver.contexts` vẫn chỉ duy trì duy nhất ngữ cảnh `NATIVE_APP`.
- **Kết quả mong đợi:** Ứng dụng từ chối tải trang, hiển thị thông báo yêu cầu nhập đúng định dạng `https://` và không sinh ra ngữ cảnh `WEBVIEW`.
