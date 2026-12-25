# Backup, flashing and restoring

A full flash backup saves everything: firmware, settings, memory channels and internal files. With it, any experiment can be undone.

## Flash map (4 MB)

<!--DIAGRAM:flash-->

| Partition | Address | Size | Contents |
| --- | --- | --- | --- |
| nvs | 0x9000 | 20 KB | settings and memory channels |
| otadata | 0xE000 | 8 KB | boot control |
| app0 | 0x10000 | 3072 KB | the firmware |
| spiffs | 0x310000 | 896 KB | logos, schemes, plans, names and My settings |
| coredump | 0x3F0000 | 64 KB | crash log |

The analyzed Mod17 and v2.20 packages use the same map. The official firmware v3.0 uses another one, described in [Compiling the code](#backup--compiling-the-code).

## Flashing mode

<!--TESTADO-->

With the main switch ON, hold BOOT and press POWER. On Windows, first install the [CH340 driver DEEPELEC provides](https://www.deepelec.com/files/dp-666/CH341SER.zip). The radio shows up as a COM port on Windows, /dev/ttyUSB0 on Linux or /dev/cu.wchusbserial… on macOS.

esptool is Espressif’s command-line tool. Install it with `pip install esptool`.

## Making the full backup

<!--TESTADO-->

```
esptool --chip esp32 --port COM3 --baud 921600 read_flash 0 0x400000 dp666_backup.bin
```

Replace COM3 with your port. If you get an error, repeat with `--baud 460800`. Keep the 4 MB file in more than one place.

## Restoring the backup

<!--TESTADO-->

```
esptool --chip esp32 --port COM3 --baud 921600 write_flash 0 dp666_backup.bin
```

The radio returns exactly to the state of the backup, with firmware, settings and memory channels.

## How flash.bat writes Mod17

The package’s script runs esptool at 921600 baud, DIO mode, 80 MHz and 4 MB. It writes the bootloader at 0x1000, the partition table at 0x8000, boot_app0 at 0xE000, the firmware at 0x10000 and the file area at 0x310000.

!!! warning "Flashing firmware erases data"
    flash.bat rewrites the whole file area (896 KB), where schemes, plans, names and My settings live. The Megatron changelog also warns that updates reset the settings. Make the backup first.

## Installing the official firmware

### Ready-made package

There are two trusted places:

- **v3.0, on [PE5PVB’s releases page](https://github.com/PE5PVB/TEF6686_ESP32/releases):** it includes a ready-made build for the DP-66X. Download that one, and the complete package (bootloader, partitions and firmware): the memory map changed, and flashing only the firmware file isn’t enough. Packages with ARS in the name are for AmateurRadioShop’s kits.
- **v2.20.8, on [DEEPELEC’s site](https://www.deepelec.com/en/dp-666/):** the package the manufacturer publishes for the DP-666.

The guide hasn’t flashed v3.0 on a DP-666 yet. The steps below are those of v2.20 and Megatron; if the package brings its own instructions, follow them.

1. Put the radio in flashing mode (see above). The wiki describes the generic way: hold BOOT while plugging in the USB cable, with the radio on and the screen dark.
2. Unzip the package and run `flash.bat` (or the flashing file that comes in it).
3. Enter the COM port. If the script doesn’t list the ports, open Device Manager (Win+R and `devmgmt.msc`) and look under Ports.
4. Wait for the message "Leaving... Hard resetting via RTS pin...". Turn the radio off, unplug the cable and turn it on again.

### Moving from v2.20 to v3.0

What to expect, from the code of both versions. Nobody has confirmed it on a DP-666 yet.

| What | After the switch |
| --- | --- |
| Settings and the 99 memory channels | should stay: they are at the same flash address, in the same format 🟡 |
| Logbook | starts empty, because it moved (release notes) |
| Wi-Fi network and password | should stay, in the same area as the settings 🟡 |
| New options | start at the factory default |

1. Make the [full backup](#backup--making-the-full-backup): it undoes any surprise.
2. Download the logbook as CSV and save the list of memory channels with the `s` command (see [Computer](#computador--logbook-memory-channels-and-time)).
3. Flash the complete v3.0 package.
4. Check a few memory channels and the settings in [Setup for Brazil](brasil.md). If something misbehaves, go back to the factory defaults with BW + encoder while powering on. That erases the memory channels.

### Compiling the code

This is for those who want to change the firmware or get the fixes released after v3.0. If you just want to use the radio, stay with the ready-made package.

1. Download the code with `git clone https://github.com/PE5PVB/TEF6686_ESP32` or as the repository ZIP.
2. In the Arduino IDE, under Preferences, add the boards URL `https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json`. Then install Espressif’s esp32 package, version 3.x, from the Boards Manager and choose the ESP32 Dev Module board.
3. Install the libraries listed at the top of the TEF6686_ESP32.ino file, each from the link there: ESP32Time, Time (TimeLib), PE5PVB’s version of TFT_eSPI (TFT_eSPI_DynamicSpeed), Hash and RX8010SJ. v3.0 also needs PNGdec, 1.1.6 or newer, which is in the Library Manager. Use Sketch → Include Library → Add .ZIP Library, without unzipping the ZIPs.
4. Under Partition scheme, choose Custom.
5. Open `src/config.h` and remove the `//` in front of `#define DEEPELEC_DP_66X`. This turns on the DP-666 defaults in v3.0. In PlatformIO, just build the `dp666` environment.

In the TFT_eSPI library’s `User_Setup.h` file (in Documents/Arduino/libraries/TFT_eSPI), keep only the lines below active and comment out everything else. The first one is only needed up to v2.20, which read the DP-666 defaults from there.

```
#define DEEPELEC_DP_66X
#define ILI9341_DRIVER
#define TFT_DMA_SUPPORT
#define TFT_CS   5
#define TFT_DC   17
#define TFT_RST  16
#define TOUCH_CS 32
#define SPI_FREQUENCY        7500000
#define SPI_READ_FREQUENCY  20000000
#define SPI_TOUCH_FREQUENCY  2500000
#define SMOOTH_FONT
```

If noise shows up around 90 MHz, lower `SPI_FREQUENCY`. To flash, click Verify, choose the port in Tools → Port, put the radio in flashing mode and click Upload. At the end, "Done uploading" appears.

!!! warning "The current code uses a different partition map"
    Since Feb 16, 2026, the repository’s `partitions.csv` gives more room to the firmware and less to files. In v3.0.0, it is 16 KB of nvs, 3,776 KB of firmware and a 256 KB file area, from 0x3C0000 on, without coredump and without OTA. In v2.20.12, the coredump took 64 KB and the file area 192 KB. The map of the packages analyzed above has 3,072 KB of firmware and an 896 KB file area. When the map changes, the file area is recreated and the logbook starts empty; settings may also return to defaults. Make the full backup first and, to go back, restore the whole backup.

## After flashing

- Calibrate touch and set up Wi-Fi again.
- Check the time zone, the NTP server and the settings in [Setup for Brazil](brasil.md).
- Only download firmware from DEEPELEC’s site, which warns that clones exist, or from PE5PVB’s GitHub. Packages from clone repositories may be for another board.

## Sources

- [DEEPELEC DP-666 — downloads](https://www.deepelec.com/en/dp-666/)
- [esptool — documentation](https://docs.espressif.com/projects/esptool/en/latest/esp32/)
- [DEEPELEC — CH341SER driver for Windows (zip)](https://www.deepelec.com/files/dp-666/CH341SER.zip)
- [SparkFun — how to install the CH340 driver, with the WCH links](https://learn.sparkfun.com/tutorials/how-to-install-ch340-drivers)
- [TEF6686_ESP32 wiki — Installing the software](https://github.com/PE5PVB/TEF6686_ESP32/wiki/Installing-the-software)
- [PE5PVB — Releases](https://github.com/PE5PVB/TEF6686_ESP32/releases/)
- [PE5PVB — v3.0, release notes (Dec 23, 2026)](https://github.com/PE5PVB/TEF6686_ESP32/releases/tag/v300)
- [PE5PVB — current partitions.csv](https://github.com/PE5PVB/TEF6686_ESP32/blob/main/partitions.csv)
- [PE5PVB — partitions.csv history](https://github.com/PE5PVB/TEF6686_ESP32/commits/main/partitions.csv)
- [Random Nerd Tutorials — ESP32 in the Arduino IDE](https://randomnerdtutorials.com/installing-the-esp32-board-in-arduino-ide-windows-instructions/)
- [Video recommended by the wiki: installing and updating the firmware](https://www.youtube.com/watch?v=cXZ5rHwfRz4)
