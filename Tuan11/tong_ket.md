# TỔNG KẾT CUỐI KHÓA – NHÓM APP 4 (A4)

**Chủ đề dự án:** Kiểm thử Tự động Ứng dụng Di động Swag Labs (Android) với Appium, Python & Page Object Model  
**Nhánh nộp bài:** `week-11`

---

## 1. Ba (03) điều nhóm đã học được

1. **Tổ chức mã nguồn bền vững theo kiến trúc Page Object Model (POM):**
   - _(Vũ Ngọc Linh – Trưởng nhóm):_ Việc tách biệt hoàn toàn bộ định vị phần tử (`locators.py`), lớp nền xử lý chờ đợi và cử chỉ (`BasePage`) khỏi kịch bản kiểm thử (`test_all_pom.py`) giúp mã nguồn sạch, dễ đọc như ngôn ngữ tự nhiên. Khi giao diện thay đổi ID phần tử, nhóm chỉ cần sửa tại 1 dòng duy nhất trong `locators.py`.
2. **Làm chủ cơ chế đồng bộ hóa và điều khiển đa thiết bị thực tế:**
   - Thay thế toàn bộ `time.sleep()` cứng nhắc bằng `WebDriverWait` kết hợp `ExpectedConditions`, đồng thời sử dụng `@pytest.fixture(params=...)` và tham số `udid` để thực thi cùng một bộ kiểm thử trên nhiều máy ảo Android khác cấu hình (`Pixel_7` API 33 và `Pixel_4_API_30` API 30).
3. **Quy trình làm việc nhóm, kiểm thử âm tính và xuất báo cáo chuyên nghiệp:**
   - Biết cách thiết kế cả kịch bản Positive lẫn Negative (tài khoản bị khóa, bỏ trống form Checkout, sai UDID), tự động chụp ảnh màn hình gắn vào báo cáo HTML (`pytest --html`) khi có lỗi và phối hợp Git theo từng nhánh tuần (`week-05` đến `week-11`).

---

## 2. Một (01) điều nhóm còn thấy khó

- **Kiểm soát độ ổn định của môi trường giả lập (Android Emulator) & độ trễ khởi tạo phiên Appium:**
  - Khi chạy đồng thời 2 máy ảo trên máy tính cá nhân hoặc chạy liên tiếp nhiều vòng lặp (3 lần liên tiếp), tiến trình ảo hóa QEMU đôi khi chiếm dụng RAM cao hoặc gặp hiện tượng treo cổng ADB / tệp khóa `.lock`, đòi hỏi phải nắm vững các lệnh xử lý hệ thống (`adb kill-server`, `taskkill`, `Cold Boot`) và tối ưu phạm vi vòng đời `pytest fixture`.

---

## 3. Một (01) điều nhóm muốn tìm hiểu thêm

- **Tích hợp kiểm thử tự động vào luồng CI/CD trên GitHub Actions & Kiểm thử song song (Parallel Execution):**
  - Muốn triển khai hoàn chỉnh workflow GitHub Actions sử dụng `android-emulator-runner` để tự động chạy bộ test POM mỗi khi nhóm `git push` hoặc tạo Pull Request.
  - Muốn tìm hiểu thêm thư viện `pytest-xdist` kết hợp nhiều cổng Appium Server (`4723`, `4725`) để chạy song song thật sự trên cả 2 máy ảo cùng một thời điểm, rút ngắn một nửa thời gian thực thi.

---

## 4. Nội dung chia sẻ nhanh 2 phút trên lớp (Hoạt động tổng kết)

> _"Kính chào thầy/cô và các bạn, đại diện Nhóm App 4 xin chia sẻ tổng kết hành trình 11 tuần kiểm thử tự động ứng dụng Swag Labs. **Ba điều lớn nhất nhóm học được** là: (1) Tư duy kiến trúc Page Object Model giúp tách bạch Locator và logic test để bảo trì cực nhanh; (2) Kỹ thuật dùng WebDriverWait và tham số hóa Fixture để chạy ổn định trên nhiều cấu hình máy ảo Android khác nhau; và (3) Quy trình làm việc nhóm chuẩn chỉnh với Git branch và báo cáo HTML tự động chụp ảnh lỗi. **Điều khó khăn nhất** nhóm từng đối mặt là sự ổn định của môi trường Emulator và tiến trình QEMU khi chạy đa thiết bị liên tục. Trong thời gian tới, **điều nhóm muốn tìm hiểu sâu hơn** là tích hợp trọn vẹn bộ kiểm thử này vào GitHub Actions CI/CD và chạy song song đa luồng với pytest-xdist. Xin cảm ơn thầy/cô và cả lớp!"_
