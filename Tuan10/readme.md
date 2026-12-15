PS D:\Application\Tuan10> adb devices
List of devices attached
emulator-5554 device
emulator-5556 device

PS D:\Application\Tuan10> adb devices

> > Get-ChildItem "$env:USERPROFILE\.android\avd\*.Pixel_7_API_33" | Select-Object Name
> > List of devices attached
> > emulator-5554 device
> > emulator-5556 device

PS D:\Application\Tuan10>pytest test_multi_avd.py -v -s
