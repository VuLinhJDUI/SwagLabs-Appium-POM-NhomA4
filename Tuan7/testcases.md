# KỊCH BẢN KIỂM THỬ (TEST CASES) - TUẦN 7 (NHÓM A4)
**Chức năng:** Đổi chế độ lưới / danh sách (Grid / List View) bằng nút Toggle  
**Ứng dụng:** Swag Labs (Android) – Màn hình PRODUCTS  

---

## TC01: Đổi chế độ hiển thị từ Lưới (Grid) sang Danh sách (List) thành công (Positive Test)
- **Mục tiêu:** Kiểm tra khi bấm nút Toggle lần 1, bố cục sản phẩm chuyển từ dạng Lưới (2 cột ngang hàng) sang dạng Danh sách (1 cột xếp dọc).
- **Dữ liệu đầu vào:** 
  - Tài khoản: `standard_user`
  - Mật khẩu: `secret_sauce`
- **Các bước thực hiện:**
  1. Mở ứng dụng Swag Labs, nhập tài khoản/mật khẩu hợp lệ và bấm nút `LOGIN`.
  2. Chờ tường minh (`Explicit Wait`) cho đến khi danh sách các thẻ sản phẩm hiển thị trên màn hình `PRODUCTS`.
  3. Lấy tọa độ (`location`) và kích thước (`size`) của 2 sản phẩm đầu tiên ở trạng thái mặc định (Grid View).
  4. Tìm nút `Toggle` (góc trên bên phải thanh tiêu đề PRODUCTS) và bấm vào.
  5. Chờ tường minh cho danh sách sản phẩm cập nhật lại giao diện và lấy lại `location`, `size` của 2 sản phẩm đầu tiên.
- **Kết quả mong đợi:**
  - **Trước khi bấm Toggle (Chế độ Lưới - 2 cột):** Sản phẩm 1 và Sản phẩm 2 nằm ngang hàng nhau nên có cùng tung độ `y` (`item1.location['y'] == item2.location['y']`) và hoành độ `x` khác nhau (`item1.location['x'] < item2.location['x']`).
  - **Sau khi bấm Toggle (Chế độ Danh sách - 1 cột):** Sản phẩm 2 xếp ngay bên dưới Sản phẩm 1 nên có cùng hoành độ `x` (`item1.location['x'] == item2.location['x']`), tung độ `y` của Sản phẩm 2 lớn hơn Sản phẩm 1 (`item2.location['y'] > item1.location['y']`), đồng thời kích thước (`size`) của thẻ sản phẩm thay đổi so với chế độ Lưới.

---

## TC02: Bấm nút Toggle 2 lần liên tiếp để quay lại chế độ Lưới ban đầu (Positive Test)
- **Mục tiêu:** Kiểm tra tính đúng đắn khi chuyển đổi qua lại giữa 2 chế độ (Lưới -> Danh sách -> Lưới).
- **Dữ liệu đầu vào:** 
  - Tài khoản: `standard_user`
  - Mật khẩu: `secret_sauce`
- **Các bước thực hiện:**
  1. Đăng nhập thành công vào màn hình `PRODUCTS`.
  2. Ghi nhận kích thước (`size`) và tọa độ (`location`) ban đầu của 2 sản phẩm đầu tiên ở chế độ Lưới.
  3. Bấm nút `Toggle` lần 1 để chuyển sang chế độ Danh sách, kiểm tra xác nhận đã chuyển sang xếp dọc.
  4. Bấm nút `Toggle` lần 2 để chuyển ngược về chế độ Lưới.
  5. Lấy lại `location` và `size` của 2 sản phẩm đầu tiên.
- **Kết quả mong đợi:**
  - Sau lần bấm thứ 2, 2 sản phẩm đầu tiên quay trở lại bố cục Lưới 2 cột ngang hàng (`item1.location['y'] == item2.location['y']` và `item1.location['x'] < item2.location['x']`), chiều rộng (`width`) của thẻ sản phẩm khôi phục về đúng kích thước Lưới ban đầu.

---

## TC03: Thao tác sai - Tìm và bấm nút Toggle khi đăng nhập thất bại / chưa vào màn hình PRODUCTS (Negative Test)
- **Mục tiêu:** Đảm bảo không thể thao tác đổi chế độ xem sản phẩm khi người dùng nhập sai thông tin đăng nhập và vẫn đang kẹt ở màn hình Login.
- **Dữ liệu đầu vào:** 
  - Tài khoản: `standard_user`
  - Mật khẩu sai: `wrong_password_123`
- **Các bước thực hiện:**
  1. Mở ứng dụng Swag Labs tại màn hình Đăng nhập.
  2. Nhập tên đăng nhập đúng nhưng mật khẩu sai, sau đó bấm nút `LOGIN`.
  3. Kiểm tra thông báo lỗi đăng nhập hiển thị trên màn hình.
  4. Cố tình dùng cơ chế chờ tường minh (`WebDriverWait` trong 3 giây) để tìm nút `Toggle` và danh sách sản phẩm trên màn hình hiện tại.
- **Kết quả mong đợi:**
  - Hệ thống hiển thị thông báo lỗi đăng nhập, không chuyển sang màn hình `PRODUCTS`.
  - Việc tìm nút `Toggle` sẽ văng ngoại lệ hết thời gian chờ (`TimeoutException`) và danh sách sản phẩm trả về rỗng (`len == 0`).