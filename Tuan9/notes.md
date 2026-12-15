# GHI CHÚ TUẦN 9 - NHÓM APP 4 (A4)

## 1. Trả lời câu hỏi đọc tài liệu trước buổi học

### Câu 1: Bài kiểm thử nào của team đang chờ chưa đúng điều kiện, nên đổi sang điều kiện nào?
- **Vấn đề cũ:** Ở `tuan-05/test_login.py`, nhóm đang dùng `implicitly_wait(10)` (chờ ngầm định) cho toàn bộ phiên làm việc, và ở một số bước bấm nút (`test-LOGIN`, `test-Menu`) chỉ dùng `presence_of_element_located` (chỉ kiểm tra phần tử có trong DOM chứ chưa chắc đã hiển thị hoặc sẵn sàng nhận thao tác bấm).
- **Cách khắc phục:**
  - Chuyển toàn bộ sang **Chờ tường minh (`WebDriverWait`)**.
  - Với các ô nhập liệu (`Username`, `Password`, `First Name`) hoặc tiêu đề xác nhận (`PRODUCTS`, `YOUR CART`): đổi sang **`EC.visibility_of_element_located`**.
  - Với các nút bấm (`LOGIN`, `Toggle`, `CONTINUE`, `CHECKOUT`): đổi sang **`EC.element_to_be_clickable`**.
  - Với danh sách sản phẩm (`test-Item`): dùng **`EC.presence_of_all_elements_located`** kết hợp bỏ qua `StaleElementReferenceException`.

### Câu 2: Tách code theo từng trang (Page Object Model - POM) có giúp bài kiểm thử dễ sửa hơn khi giao diện thay đổi không?
- **Có, giúp bảo trì dễ dàng hơn rất nhiều.**
- **Lý do:** Khi áp dụng Page Object Model (ví dụ tách thành `LoginPage`, `ProductsPage`, `CheckoutPage`), toàn bộ các định danh phần tử (Locators như `ACCESSIBILITY_ID`, `XPATH`) và hàm thao tác của từng màn hình được gom tập trung vào một lớp duy nhất. Nếu ứng dụng cập nhật giao diện làm đổi ID của nút `LOGIN`, nhóm chỉ cần sửa đúng **1 dòng duy nhất** trong `LoginPage` thay vì phải đi tìm và sửa thủ công trong hàng chục file test case khác nhau.

---

## 2. Tổng hợp các lỗi đã phát hiện & cách sửa trong Tuần 9

| STT | File kiểm thử | Lỗi gặp phải | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `tuan-05/test_login.py` | `NoSuchElementException` ở test case 2 và 3 | Đặt `options.no_reset = True` khiến app giữ nguyên trạng thái đã đăng nhập từ test case 1 | Đổi thành `options.no_reset = False` và thay `implicitly_wait` bằng `WebDriverWait` |
| 2 | `tuan-07/test_toggle_view.py` | `StaleElementReferenceException` khi bấm Toggle lần 2 | Ứng dụng xóa các thẻ sản phẩm cũ để vẽ lại layout mới trong lúc `lambda` đang đọc `.location` | Truyền `ignored_exceptions=(StaleElementReferenceException, IndexError)` vào `WebDriverWait` |
| 3 | `tuan-09/test_keyboard_keys.py` | Nút `test-CONTINUE` ở màn hình Checkout không bấm được | Bàn phím ảo bật lên che khuất phần nút bấm ở cạnh dưới màn hình | Kiểm tra `if driver.is_keyboard_shown(): driver.hide_keyboard()` trước khi bấm `CONTINUE` |

---
