# GHI CHÚ HỌC TẬP TUẦN 8 - NHÓM APP 4 (A4)

## 1. Trả lời các câu hỏi đọc tài liệu trước buổi học

### Câu 1: Vì sao nên tạo báo cáo dạng một file duy nhất (`--self-contained-html`) khi gửi cho người khác?

- **Lý do:** Mặc định khi xuất báo cáo HTML thông thường, `pytest-html` sẽ tạo ra file `report.html` đi kèm một thư mục phụ `assets/` chứa các tệp CSS, JavaScript và hình ảnh định dạng. Nếu chỉ gửi riêng file `report.html` qua email, Zalo hoặc đẩy lên GitHub mà thiếu thư mục `assets/`, người nhận mở lên sẽ bị mất toàn bộ giao diện, màu sắc và không bấm xem chi tiết lỗi được.
- **Giải pháp:** Thêm cờ `--self-contained-html` giúp nhúng toàn bộ mã CSS, JS và ảnh chụp (nếu có) vào bên trong duy nhất một tệp `report.html`, đảm bảo gửi đi đâu mở bằng trình duyệt cũng hiển thị đầy đủ, sắc nét.

### Câu 2 (Team A4): Chuyển sang ngữ cảnh trang web bằng lệnh nào?

- **Lệnh sử dụng:** Dùng `driver.switch_to.context(ten_ngu_canh_webview)` (trong đó tên ngữ cảnh lấy từ danh sách `driver.contexts`, thường có dạng `"WEBVIEW_com.swaglabsmobileapp"`).
- **Quy trình chuẩn:**
  1. Kiểm tra ngữ cảnh hiện tại: `driver.current_context` (đang là `"NATIVE_APP"`).
  2. Chờ ngữ cảnh WebView xuất hiện: `WebDriverWait(driver, 20).until(lambda d: len(d.contexts) > 1)`.
  3. Chuyển sang WebView: `driver.switch_to.context(webview_name)`.
  4. Sau khi thao tác xong với phần tử web (`By.LINK_TEXT`, `title`, `current_url`), chuyển lại về ứng dụng gốc bằng `driver.switch_to.context("NATIVE_APP")`.

### Câu 3 (Tùy chọn - pytest Fixtures): Có thể gom phần mở và đóng trình duyệt/ứng dụng vào một chỗ dùng chung không?

- **Có.** Sử dụng `@pytest.fixture` kết hợp từ khóa `yield` trong `pytest` (hoặc đặt trong file `conftest.py` để dùng chung cho nhiều file test).
- Phần code trước `yield` thực hiện khởi tạo `UiAutomator2Options` và mở kết nối `webdriver.Remote(...)`; sau khi hàm test chạy xong (dù `PASSED` hay `FAILED`), `pytest` tự động chạy tiếp phần code sau `yield` (`driver.quit()`) để đóng phiên làm việc sạch sẽ.

---

## 2. Danh sách bài kiểm thử còn lỗi hoặc chạy lúc được lúc không (Để xử lý ở Tuần 9)

Sau khi chạy toàn bộ bộ kiểm thử của nhóm để xuất `report.html`, nhóm A4 ghi nhận các điểm chưa ổn định sau để khắc phục triệt để trong Tuần 9:

1. **`tuan-05/test_login.py`:** Đang dùng `implicitly_wait(10)` thay vì chờ tường minh (`WebDriverWait`), và cần kiểm tra kỹ tùy chọn `options.no_reset = False` để tránh việc test case sau bị kẹt lại ở màn hình `PRODUCTS` của test case trước.
2. **`tuan-07/test_toggle_view.py`:** Khi bấm nút `test-Toggle` lần 2 để chuyển từ Danh sách về lại Lưới, ứng dụng xóa các thẻ phần tử cũ để vẽ lại layout mới gây ra lỗi chập chờn `StaleElementReferenceException` nếu `WebDriverWait` chưa cấu hình `ignored_exceptions`.
3. **`tuan-08/test_webview.py`:** Thời gian tải trang web bên trong WebView phụ thuộc vào tốc độ mạng của máy ảo Android; khi mạng chậm hoặc Chromedriver khởi tạo lần đầu, thời gian chờ có thể kéo dài hơn 15–20 giây.

---

## 3. Ghi chú cá nhân của từng thành viên & Nhật ký sử dụng AI

### Thành viên 1: Vũ Ngọc Linh

- **Điều đã học được:** Hiểu cơ chế hoạt động của ứng dụng lai (Hybrid App) gồm hai lớp ngữ cảnh `NATIVE_APP` và `WEBVIEW`. Biết cách dùng `driver.contexts`, `driver.switch_to.context()` và chuyển sang dùng `By.LINK_TEXT`, `driver.title`, `driver.current_url` như khi kiểm thử Web. Biết cách xuất báo cáo HTML tự đóng gói với `pytest-html`.
- **Nhật ký sử dụng AI:**
  - _Đã hỏi AI điều gì:_ Hỏi cách viết kịch bản kiểm thử WebView trên app Swag Labs sử dụng đầy đủ `contexts`, `current_context`, `switch_to.context`, `WebDriverWait (lambda)`, `By.LINK_TEXT`, `title`, `current_url` và cách xuất báo cáo `report.html` một file duy nhất.
  - _Câu trả lời của AI có đúng không:_ Đúng và bám sát cấu trúc ứng dụng Swag Labs (sử dụng URL `https://example.com` để kiểm thử liên kết `"More information..."` bằng `By.LINK_TEXT`).
  - _Mình hiểu thêm được gì:_ Nắm được quy tắc bắt buộc phải chuyển lại ngữ cảnh `NATIVE_APP` sau khi thao tác xong trong `WEBVIEW`, cũng như cách dùng tham số `--allow-insecure chromedriver_autodownload` cho Appium Server khi kiểm thử WebView.
