-Kiểm tra kết nối
adb devices

-Khởi chạy Appium Server
appium

-Chạy các file kiểm thử trong thư mục tuan-11
pytest test_all_pom.py -v --html=report_tuan11.html --self-contained-html

-Chạy lại toàn bộ bộ test 3 lần liên tiếp để lấy báo cáo ổn định
1..3 | ForEach-Object { pytest test*all_pom.py -v --html="report_run*$\_.html" --self-contained-html }

-Chạy riêng lẻ một kịch bản cụ thể (Luồng Checkout & Multi-AVD)
pytest test_all_pom.py -k "test_05_checkout_end_to_end" -v

-Xem báo cáo HTML và ảnh chụp màn hình lỗi
start report_tuan11.html
