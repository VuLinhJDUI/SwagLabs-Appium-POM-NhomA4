# GHI CHÚ TUẦN 6 - NHÓM A4

## 1. Trả lời câu hỏi chuẩn bị trước buổi học
- **WebDriver khác Selenium IDE và Selenium Grid ở đâu?**
  + WebDriver: Lập trình bằng code (Python, Java...) để linh hoạt tạo kịch bản tự động hóa sâu.
  + IDE: Công cụ add-on dùng để "Record & Play" (ghi hình - phát lại), không cần code, phù hợp test nhanh.
  + Grid: Máy chủ phân phối, dùng để chạy song song 1 lúc nhiều test script trên nhiều máy ảo/trình duyệt khác nhau.
- **Vẽ lại đường đi của một lệnh:** Code Python --> Giao thức HTTP --> Appium Server --> UiAutomator2 Driver --> Ứng dụng trên Android.
- **Vì sao UI Test nên ít và chọn lọc?** Vì chi phí viết/bảo trì tốn kém, tốc độ chạy rất chậm, và quá dễ thất bại (flaky) do những biến động siêu nhỏ về mặt giao diện/ID html.