# GHI CHÚ TUẦN 10 - NHÓM APP 4 (A4)

## 1. Những điểm cần sửa sau buổi tập dượt trình bày & demo của Nhóm App 4

_(Đáp ứng yêu cầu nộp bài Tuần 10: ghi nhận ít nhất 3 ý cần cải thiện sau buổi tập dượt nội bộ)_

1. **Tối ưu bố cục chia đôi màn hình khi Live Demo (Tăng cỡ chữ Terminal & VS Code):**
   - _Vấn đề phát hiện khi tập dượt:_ Khi chia đôi màn hình giữa VS Code/PowerShell và máy ảo Android trên máy chiếu, cỡ chữ mặc định trong Terminal hơi nhỏ khiến người ngồi dưới khó đọc log `PASSED/FAILED` và các dòng code `WebDriverWait`.
   - _Cách sửa:_ Nâng `terminal.integrated.fontSize` và `editor.fontSize` trong VS Code lên `16px` trước giờ trình bày, đồng thời thu gọn thanh Sidebar Explorer (`Ctrl + B`) khi chạy demo.

2. **Chuẩn bị sẵn tham số khởi động Appium Server & kịch bản dự phòng trước giờ lên bục:**
   - _Vấn đề phát hiện khi tập dượt:_ Khởi động lạnh Appium Server và xóa dữ liệu app (`no_reset = False`) qua 4 thư mục mất khoảng 3–4 phút, dễ làm lố khung thời gian 12 phút nếu gặp trục trặc giữa chừng.
   - _Cách sửa:_ Bật sẵn Appium Server với cờ `--allow-insecure uiautomator2:chromedriver_autodownload` và mở sẵn 2 máy ảo AVD trước khi đến lượt nhóm; đồng thời mở sẵn tab chứa video demo dự phòng 3 phút để chuyển sang ngay nếu máy ảo phản hồi chậm.

3. **Rà soát đồng đều khả năng giải thích code của tất cả thành viên (Chuẩn bị cho hỏi đáp ngẫu nhiên):**
   - _Vấn đề phát hiện khi tập dượt:_ Trong phần hỏi đáp giả định, một số thành viên nắm rõ luồng chạy của chức năng mình phụ trách nhưng chưa giải thích trôi chảy cơ chế `ignored_exceptions=(StaleElementReferenceException, IndexError)` ở Tuần 7 và `switch_to.context()` ở Tuần 8.
   - _Cách sửa:_ Cả nhóm đã thống nhất bảng tóm tắt các hàm cốt lõi (`WebDriverWait`, `location/size`, `switch_to.context`, `AndroidKey`, `UiAutomator2Options`) và tập dượt lại lượt hỏi chéo ngẫu nhiên để mọi thành viên đều giải thích được bất kỳ đoạn code nào trong kho mã của team.

4. **Siết chặt thời lượng thuyết trình Slide (tối đa 7 phút 30 giây) để dành trọn 4 phút cho Live Demo:**
   - _Vấn đề phát hiện khi tập dượt:_ Phần giới thiệu lộ trình từ Tuần 5 đến Tuần 8 bị kéo dài quá 9 phút, làm phần chạy demo trực tiếp bị vội ở cuối giờ.
   - _Cách sửa:_ Cắt giảm lời thoại lặp lại ở Slide 2 và Slide 4, tập trung đi thẳng vào phần nâng cấp `Explicit Wait`, kết quả sửa 4 lỗi thực tế và chạy demo trực tiếp.

---

## 2. Trả lời câu hỏi đọc tài liệu trước buổi học (Page Object Model)

### Câu hỏi: Nếu trang web / ứng dụng đổi ID của một phần tử, team phải sửa những chỗ nào trong code?

- **Với cách viết hiện tại (chưa áp dụng Page Object Model):** Các định danh phần tử (như `ACCESSIBILITY_ID = "test-LOGIN"`, `"test-Username"`, `"test-Menu"`) đang nằm rải rác bên trong các hàm hỗ trợ và hàm kiểm thử của từng tuần (`tuan-05/test_login.py`, `tuan-07/test_toggle_view.py`, `tuan-08/test_webview.py`, `tuan-09/test_keyboard_keys.py`, `tuan-10/test_multi_avd.py`). Do đó, nếu ứng dụng Swag Labs đổi ID của nút `test-LOGIN`, team phải tìm kiếm và sửa lại ở **tất cả các file và hàm test** có gọi tới phần tử đó (dễ bỏ sót và phát sinh lỗi dây chuyền).
- **Khi áp dụng Page Object Model (POM):** Toàn bộ Locator của từng màn hình được gom vào một lớp riêng (ví dụ `LoginPage.LOGIN_BTN = (AppiumBy.ACCESSIBILITY_ID, "test-LOGIN")`). Khi ID phần tử thay đổi, team chỉ cần sửa **duy nhất 1 dòng** khai báo hằng số Locator trong lớp Page tương ứng, toàn bộ các file test case phía trên tự động cập nhật mà không cần chỉnh sửa.

---

## 3. Ghi chú cá nhân & Nhật ký sử dụng AI (Tuần 10)

### Thành viên 1: Vũ Ngọc Linh

- **Điều đã học được:** Biết cách sử dụng `adb devices` để kiểm tra nhiều máy ảo chạy song song, cấu hình `UiAutomator2Options` với `udid`, `avd`, `platformVersion` và dùng `@pytest.fixture(params=...)` để chạy tự động một bộ kiểm thử trên nhiều cấu hình thiết bị khác nhau. Rút kinh nghiệm thực tế về quản lý thời gian và chia sẻ kiến thức code đồng đều trong nhóm sau buổi tập dượt.
- **Nhật ký sử dụng AI:**
  - _Đã hỏi AI điều gì:_ Hỏi cách viết fixture `pytest` có tham số (`params`) truyền `udid`, `avd`, `platformVersion` vào `UiAutomator2Options` để chạy trên 2 máy ảo Android và lập danh sách các điểm cần chỉnh sửa sau buổi tập dượt demo.
  - _Câu trả lời của AI có đúng không:_ Đúng. AI hướng dẫn bổ sung hàm kiểm tra `adb devices` trước khi khởi tạo driver để tự động bỏ qua (`pytest.skip`) nếu một trong hai AVD chưa bật, tránh làm treo phiên chạy.
  - _Mình hiểu thêm được gì:_ Hiểu rõ vai trò của `udid` trong việc định tuyến lệnh ADB chính xác tới từng máy ảo khi có nhiều thiết bị kết nối cùng lúc.

### Thành viên 2: [Điền tên thành viên 2]

- **Điều đã học được:** Nắm vững cách kiểm tra tính tương thích giao diện (`get_window_size()`, `location`, `size`) trên hai độ phân giải màn hình khác nhau và luyện tập giải thích mã nguồn Tuần 7, Tuần 8.
- **Nhật ký sử dụng AI:** [Ghi lại nội dung đã hỏi AI hoặc ghi "Không sử dụng AI trong tuần này"].

### Thành viên 3: [Điền tên thành viên 3]

- **Điều đã học được:** Hiểu cách bắt ngoại lệ `WebDriverException` khi cấu hình sai `udid` thiết bị và hoàn thiện kỹ năng trình bày phần nhật ký chạy hồi quy 3 lần liên tiếp.
- **Nhật ký sử dụng AI:** [Ghi lại nội dung đã hỏi AI hoặc ghi "Không sử dụng AI trong tuần này"].
