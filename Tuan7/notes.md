# GHI CHÚ HỌC TẬP TUẦN 7 - NHÓM APP 4 (A4)

## 1. Trả lời các câu hỏi đọc tài liệu trước buổi học

### Câu 1: Vì sao không nên dùng lệnh `time.sleep` để chờ trong kiểm thử tự động?
- **Lãng phí thời gian (Chờ thừa):** Nếu đặt `time.sleep(5)` nhưng ứng dụng chỉ mất 1 giây để tải xong phần tử, bài kiểm thử vẫn phải đứng đợi đủ 5 giây. Khi dự án có hàng trăm bài test, tổng thời gian bị lãng phí sẽ rất lớn.
- **Không ổn định / Dễ gãy (Chờ thiếu):** Nếu hôm đó máy ảo Android bị lag hoặc mạng chậm khiến ứng dụng mất 5.5 giây mới hiện phần tử, lệnh `time.sleep(5)` hết giờ và dòng code tìm phần tử tiếp theo sẽ báo lỗi `NoSuchElementException` ngay lập tức.
- **Giải pháp thay thế:** Dùng `WebDriverWait` (Chờ tường minh) để kiểm tra liên tục theo chu kỳ (mặc định mỗi 0.5 giây). Phần tử hiện ra ở giây thứ mấy thì chạy tiếp ngay ở giây đó, vừa nhanh vừa an toàn.

### Câu 2: Chờ "phần tử hiển thị" (`visibility_of_element_located`) khác chờ "phần tử bấm được" (`element_to_be_clickable`) thế nào?
- **Chờ phần tử hiển thị (`visibility_of_element_located`):** Chỉ kiểm tra phần tử đã có mặt trong cây giao diện (DOM/Hierarchy) VÀ đang hiển thị trên màn hình (không bị ẩn, có chiều rộng `width > 0` và chiều cao `height > 0`). Tuy nhiên, phần tử lúc này có thể đang bị vô hiệu hóa (`enabled = false`) hoặc chưa sẵn sàng nhận tương tác.
- **Chờ phần tử bấm được (`element_to_be_clickable`):** Nghiêm ngặt hơn — phần tử vừa phải **đang hiển thị** (`visible`), vừa phải ở trạng thái **kích hoạt** (`enabled = true`) để sẵn sàng nhận thao tác `.click()` mà không gây lỗi.

---

## 2. Nhận xét về thí nghiệm Có và Không có lệnh chờ trên lớp

- **Khi chạy bài kiểm thử KHÔNG có lệnh chờ (`test_1_without_wait`):**
  - **Hiện tượng:** Ngay sau dòng lệnh `login_button.click()`, Python chỉ mất vài mili-giây để chuyển sang dòng lệnh tìm phần tử trên màn hình `PRODUCTS`. Trong khi đó, ứng dụng Swag Labs trên máy ảo Android cần khoảng 1–2 giây để xử lý đăng nhập và chuyển cảnh (render giao diện mới).
  - **Kết quả:** Bài test lập tức bị **FAILED** với lỗi `selenium.common.exceptions.NoSuchElementException: An element could not be located on the page using the given search parameters`.
- **Khi thêm lệnh chờ tường minh (`test_2_with_explicit_wait` với `WebDriverWait` và `EC`):**
  - **Hiện tượng:** Sau khi bấm `LOGIN`, `WebDriverWait(driver, 15).until(...)` giữ cho kịch bản kiên nhẫn kiểm tra cho tới khi màn hình `PRODUCTS` và nút `test-Toggle` thực sự xuất hiện trên giao diện rồi mới thao tác tiếp.
  - **Kết quả:** Bài kiểm thử chạy **PASSED** 100% qua nhiều lần chạy liên tiếp, hoàn toàn loại bỏ hiện tượng lúc chạy được lúc không (flaky test).
