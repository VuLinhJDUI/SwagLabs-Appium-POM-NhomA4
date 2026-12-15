-Khởi động Appium Server
appium --allow-insecure uiautomator2:chromedriver_autodownload

-Chạy lại toàn bộ file test_webview.py
pytest test_webview.py -v -s

-Chạy tổng hợp toàn bộ bộ kiểm thử và xuất báo cáo report.html của Tuần 8:
cd D:\Application
pytest Tuan5 Tuan7 Tuan8 --html=Tuan8/report.html --self-contained-html -v