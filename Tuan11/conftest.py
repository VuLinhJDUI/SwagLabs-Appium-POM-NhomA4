import base64
import subprocess
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options


AVD_CONFIGS = [
    {
        "udid": "emulator-5554",
        "avd": "Pixel_7",
        "platformVersion": "13",
        "label": "AVD1-Pixel7-API33",
    },
    {
        "udid": "emulator-5556",
        "avd": "Pixel_4_API_30",
        "platformVersion": "11",
        "label": "AVD2-Pixel4-API30",
    },
]


def get_connected_udids() -> set:
    result = subprocess.run(["adb", "devices"], capture_output=True, text=True, check=False)
    udids = set()
    for line in result.stdout.splitlines()[1:]:
        parts = line.strip().split()
        if len(parts) >= 2 and parts[1] == "device":
            udids.add(parts[0])
    return udids


def build_driver(config: dict):
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.udid = config["udid"]
    options.avd = config["avd"]
    options.platform_version = config["platformVersion"]
    options.app_package = "com.swaglabsmobileapp"
    options.app_activity = ".MainActivity"
    options.app_wait_activity = "*"
    options.adb_exec_timeout = 60000
    options.no_reset = False
    return webdriver.Remote("http://127.0.0.1:4723", options=options)


@pytest.fixture(scope="function")
def driver(request):
    connected = get_connected_udids()
    primary = AVD_CONFIGS[0]
    if primary["udid"] not in connected:
        pytest.skip(f"Thiết bị chính {primary['udid']} chưa khởi động trong adb devices.")
    drv = build_driver(primary)
    request.node._driver = drv
    yield drv
    drv.quit()


@pytest.fixture(
    scope="function",
    params=[pytest.param(cfg, id=cfg["label"]) for cfg in AVD_CONFIGS],
)
def multi_avd_driver(request):
    config = request.param
    connected = get_connected_udids()
    if config["udid"] not in connected:
        pytest.skip(f"Bỏ qua {config['label']}: {config['udid']} chưa bật.")
    drv = build_driver(config)
    request.node._driver = drv
    yield drv, config
    drv.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = getattr(item, "_driver", None)
        if drv is not None:
            try:
                png_b64 = drv.get_screenshot_as_base64()
                pytest_html = item.config.pluginmanager.getplugin("html")
                if pytest_html is not None:
                    extra = getattr(report, "extras", [])
                    extra.append(pytest_html.extras.image(png_b64, mime_type="image/png"))
                    report.extras = extra
            except Exception:
                pass
