# First boot and keyboard learning

[Build manual](../README.md) · 5 of 7 · [Next → Output](06-service.md)

## Start with the loose board

1. Select **SAFE**. Unplug J7, J8 and J9. Connect only a USB-C data cable to your computer. Keep the board on an insulated surface.
2. Install Python 3 and [Arduino CLI](https://arduino.github.io/arduino-cli/latest/installation/). Use a POSIX shell such as Terminal on macOS. From the repository root run the following once. Skip the first command if the Espressif index is already configured.

```sh
arduino-cli config add board_manager.additional_urls https://espressif.github.io/arduino-esp32/package_esp32_index.json
arduino-cli core update-index
arduino-cli core install esp32:esp32@3.2.1
cd firmware
test ! -e Learn/Local.h && sh program.sh ports
```

3. If Local.h exists, move it outside Learn before continuing. Substitute the actual port shown above. If the device is missing, hold BOOT, tap RESET, release BOOT and list ports again.

```sh
PORT=/dev/cu.usbmodem101
sh program.sh flash "$PORT"
sh program.sh monitor "$PORT"
```

4. At 115200 baud, record the device password printed every three seconds. Samples should advance without new sync errors. With no machine, an idle reader and no scan are expected. A valid signature only tests part of the reader path.

## Connect a phone or computer

Join **Carbon-AX15** with that password. Stay connected if warned about missing internet. Visit [the setup page](http://192.168.4.1). Direct mode accepts one client. You can keep using it without a router.

To share through a router, enter a protected 2.4 GHz network name and its 8–63 character password in network settings while on SAFE. After reboot join that network on your phone. Open [carbon-ax15.local](http://carbon-ax15.local) or find the IP in the router client list. Enter username **carbon** and the **device** password. Bookmark the page. If joining fails at boot, setup Wi-Fi returns after about 15 seconds. To change routers, forget the network in SAFE and reconnect directly.

Use a trusted private network. HTTP traffic is unencrypted, even with Digest login. Anyone with access can potentially read typing or operate an armed board. Keep the password, serial log, maps and transcripts private. Credentials persist in flash. Never forward the port to the internet.

## Learn the machine

Disconnect USB. Proceed only after [electrical qualification](04-power.md). Have the technician install the verified harnesses with power isolated, leave SAFE selected, close the case and load scrap paper. Use Wi-Fi alone.

![Swiss AX-15 keyboard used for the 61 prompts](photos/keyboard.jpg)

1. Observe an idle minute. Stop for rising sync faults, spurious contacts or absent scan. Compare raw CSV recordings at idle and holding Shift with `python3 analyze_scan.py idle.csv shift.csv` in the firmware directory. Recording interrupts normal events. Sample gaps can hide narrow pulses. Verify polarity against measured waveforms. Polarity changes are for reading on SAFE only.
2. Select **Learn next** or a pictured key. Hold only the prompted key for about 0.2 seconds. Release fully and wait for Saved. A prompt expires after 15 seconds. Remap mistakes by selecting the key again. Test movement and correction keys with room for the carriage and paper to move.
3. Work through all 61 positions including both Shifts, Code, Lock and Correction. Only the Shifts may share a cell. Green legends use existing keys. PITCH and LINE are mechanical. Never sweep the 72 possible contacts to discover functions.
4. Export the map and save a copy beside your measurements. Reboot and confirm the mapping remains. Test each key twice in a different order. Compare the last detected contact with the key pressed and the paper, especially accented characters, Shift, Lock, Code and repeats. Record mismatches before attempting output.

Continue to [controlled output tests](06-service.md). For mapping alone stay on SAFE.
