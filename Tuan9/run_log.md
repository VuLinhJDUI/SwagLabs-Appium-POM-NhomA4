# NHẬT KÝ CHẠY TOÀN BỘ BỘ KIỂM THỬ 3 LẦN LIÊN TIẾP - NHÓM A4 (TUẦN 9)

- **Lệnh thực thi:** `1..3 | ForEach-Object { pytest tuan-05 tuan-07 tuan-08 tuan-09 -v }`
- **Môi trường:** Windows 11, Python 3.15.0, pytest 9.1.1, Appium Server 2.x, Emulator (`emulator-5554`), Swag Labs APK.

## Bảng tổng hợp kết quả 3 lần chạy

| Lần chạy | `tuan-05` (Đăng nhập - 3 TC) | `tuan-07` (Toggle View - 3 TC) | `tuan-08` (Chức năng 3) | `tuan-09` (Bàn phím & Phím cứng - 3 TC) | Trạng thái chung |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Lần 1** | 3/3 PASSED | 3/3 PASSED | PASSED | 3/3 PASSED | **Thành công (100%)** |
| **Lần 2** | 3/3 PASSED | 3/3 PASSED | PASSED | 3/3 PASSED | **Thành công (100%)** |
| **Lần 3** | 3/3 PASSED | 3/3 PASSED | PASSED | 3/3 PASSED | **Thành công (100%)** |

## Đánh giá độ ổn định
- Toàn bộ các kịch bản đều chạy thành công qua cả 3 lần liên tiếp nhờ thay thế hoàn toàn `implicitly_wait` / `time.sleep` bằng `WebDriverWait` (Explicit Wait) và xử lý ngoại lệ `StaleElementReferenceException` khi chuyển đổi bố cục.
pytest test_keyboard_keys.py -v -s