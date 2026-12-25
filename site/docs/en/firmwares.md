# Firmware: Megatron vs. official

The DP-666 accepts two firmware lines. Switching from one to the other is not an update: menus and features change and the settings are reset.

## The two lines

- **Megatron:** third-party firmware, closed source, focused on touch. According to DEEPELEC, it supports the physical keypad, reduces screen interference, improves MW and SW and only has Chinese and English. Published versions: mod15 (Oct 22 and Nov 3, 2024), mod16 (Feb 18, 2025) and mod17 (Apr 5, 2025, with RTC support). Judging by its internal strings, it was built on PE5PVB’s code from the v2.00 era, from December 2023.
- **Official firmware (PE5PVB):** open source (GPLv3), with 23 languages, Portuguese and English among them. DEEPELEC’s packages range from v2.11.3 (August 2024) to v2.20.8 (February 2026, with RTC). The newest version is v3.0, which PE5PVB released on GitHub on Dec 23, 2026, with a ready-made build for the DP-66X.

## Which one to choose

| You want | Firmware |
| --- | --- |
| To hear amateur radio (SSB and CW), aviation and other services, or to see the spectrum of the band | official firmware v3.0 |
| The official firmware package the manufacturer publishes on its site, with months of use | official firmware v2.20.8 |
| Scheduled reception plans, time-based memory channels and the other [exclusive features](mod17.md) | Megatron Mod17 |

Whichever you pick, make a [full backup](backup.md) first. With it, going back takes a few minutes.

## What v3.0 brought

- **SSB, CW, SAM and narrow FM:** the radio now receives amateur radio and other services, with Morse, RTTY and PSK31 as text on the screen. No version did this before.
- **VHF from 108 to 327 MHz:** aviation, amateur radio and VHF services.
- **Spectrum on the screen:** of the whole band or of an FM station’s signal.
- **AM with 14 filters,** from 1.8 to 17 kHz, and noise reduction. v2.20 has four filters.
- **FMSI on the DP-666:** the stereo improvement that used to exist only on other chips.
- **Rebuilt RDS,** with RDS2 logos, and the EiBi schedule, which names the station on shortwave.

**What to weigh:** the version is only days old, and there are no published tests of SSB and VHF on a DP-666 yet. The first report from an owner, on the SWLing Post, praises the new AM filters and says the rest was still to be tested. The new controls are in [Using the official firmware](oficial.md).

## Do I need to modify the radio?

No. Everything v3.0 brought is software: there is no need to open the radio, solder or buy a module. Flashing is done over the USB cable. The v3.0.0 code supports the V102, the DP-666’s tuner, for SSB, SAM, CW, RTTY, PSK31, narrow FM, VHF and the spectrum. Those functions are loaded into the tuner each time the radio turns on, so nothing changes in it permanently.

| Feature | On the DP-666 |
| --- | --- |
| SSB, SAM, CW, RTTY, PSK31 and narrow FM | works without modification |
| VHF and spectrum | works without modification; above 210.3 MHz, the code warns of gaps |
| Shortwave station names (EiBi) | needs Wi-Fi once, to download the schedule, and the right time |
| Station logo | depends on the station transmitting RDS2 |
| AGC slow and AGC fast in SSB | the option appears, but only has an effect on the V205 tuner |
| Full RDS search (FullSearch RDS) | not available: it requires the V205 |

Swapping the tuner for the last two isn’t worth it. What really improves reception is the antenna: see [Antennas](antenas.md). "Works" means the code supports it; there is no published test yet of SSB and VHF quality on the DP-666.

## Megatron Mod17

### Pros

- **Points highlighted by DEEPELEC:** physical keypad support, less screen interference and better MW and SW listening.
- **Features the official firmware doesn’t have:** auto search schemes, reception plans with times to turn on and off, time-based memory channels (TTM), names per frequency, notifications, automatic theme switching and still screen. See [Hidden features of Mod17](mod17.md).

### Cons

- **Closed source and no updates:** the newest published version is mod17, from Apr 5, 2025. On Oct 9, 2026, a DP-666 owner asked on GitHub where to find a newer Megatron and got no answer.
- **Languages:** only Chinese and English.
- **No recovery for a stuck tuner:** the official firmware got that fix on Nov 13, 2026 (see "Tuner: !None!" in [Common problems](problemas.md)).
- **Uncertain integrations:** fm-dx-webserver compatibility arrived in the official firmware in v2.10, after Megatron’s base. Mod17 has some of those commands, but use with XDR-GTK and fm-dx-webserver has not been confirmed.

## Official firmware

### Pros

- **Open source and active development,** with menus in 23 languages.
- **DP-666 support:** the firmware detects the keypad on its own at power-on, package v2.20.8 brought the RTC, several keypad fixes arrived in November 2026 and v3.0 has its own build for the DP-66X.
- **Features Megatron doesn’t have:** SSB, VHF and spectrum (v3.0), a station log (logbook), saving memory channels from a PC and declared support for XDR-GTK and fm-dx-webserver.
- **Recovery for a stuck tuner:** in the code since Nov 13, 2026, so v3.0 has it.

### Cons

- **You lose Megatron’s exclusive features.**
- **A different interface:** screens, menus and touch areas change, and touch has to be calibrated again.
- **Nothing carries over:** settings and memory channels don’t move from one firmware to the other. If Mod17 answers the `s` command over USB, you can export the list of memory channels first.
- **DEEPELEC’s site stopped at v2.20.8,** from Feb 21, 2026. v3.0 comes straight from PE5PVB, and the manufacturer hasn’t published it yet (checked on Dec 24, 2026).

!!! note "Compiling for the DP-666"
    In the official code, the DP-666 defaults (Portable touch model, rotated screen, encoder direction and colors) only come if the build defines the `DEEPELEC_DP_66X` option. The DP-66X build of v3.0 already defines it. Without it, those items have to be set by hand after flashing: see [Upside-down screen](#problemas--startup-and-firmware). The step-by-step is in [Backup and flashing](backup.md), and everyday use in [Using the official firmware](oficial.md).

## How to test without risk

1. Charge the battery and make a [full flash backup](backup.md).
2. Export the memory channels with the `s` command over USB or take a photo of the list.
3. Download the official firmware: v2.20.8, from DEEPELEC’s site, or v3.0, from PE5PVB’s releases page. For v3.0, choose the DP-66X build and the complete package, because the memory map changed. The author warns that flashing only the firmware file isn’t enough.
4. Flash it: main switch ON, hold BOOT, press POWER and run `flash.bat` or the flashing file that comes in the package.
5. Check that the model is set to Portable touch (Device settings), calibrate touch (power on holding BW + MODE) and set up Wi-Fi again.
6. To go back, flash the backup. The radio returns exactly as it was, with the previous firmware, settings and memory channels.

## Firmware screens

Two photos of the screen of a DP-666 running Megatron Mod17, taken for this guide:

<div class="fotos">
<figure class="foto foto-larga"><img src="img/dp666-tela-mod17.webp" width="960" height="720" loading="lazy" alt="Megatron Mod17 main screen on FM, tuned to 103.50 MHz. Top row, left to right: tuning offset indicator, stereo, mute, RDS, 236 kHz bandwidth, Wi-Fi and battery at 73%. Left of the frequency, MAN, AUTO and MEM; right of it, AUTO BW, iMS and EQ. In the middle, the S and M meters and a 53.9 dBµV signal, with C/N of 34 dB. At the bottom, PTY Pop Music, PS, the clock and RT. The station name and text are blurred."><figcaption>Main screen on Megatron Mod17, on FM</figcaption></figure>
<figure class="foto foto-larga"><img src="img/dp666-tela-mod17-rds.webp" width="960" height="720" loading="lazy" alt="Megatron Mod17 advanced RDS view. At the top, 254 kHz bandwidth. Then ERRORS with blocks A, B, C and D in green and the TP, TA, AF-B, TMC, RT+, EON and S/M flags; on the right, 103.50 MHz and 54.0 dBµV. Next, PS, an empty PI, PTY Pop Music and PTYN N/A; a row of dots; RT+, EON and AF with no data; Dynamic PTY, Artif. head and Compressed in red and Has stereo in green; ECC, LIC and PIN N/A; and RT. The station name and text are blurred."><figcaption>Advanced RDS view on Megatron Mod17</figcaption></figure>
</div>

<p class="fotos-credito">Photos: mflipe, under the CC BY 4.0 license. The station name and text are blurred.</p>

The screenshots published by DEEPELEC are copyrighted, and the license of the images on PE5PVB’s wiki isn’t explicit. So the guide doesn’t copy them: each item below opens the image on the original site. Radio World shows a photo of a DP-666 running v3.0 in its launch story.

<!--REFS:telas-->

## Sources

- [DEEPELEC DP-666 — firmware and screenshots](https://www.deepelec.com/en/dp-666/)
- [PE5PVB/TEF6686_ESP32](https://github.com/PE5PVB/TEF6686_ESP32)
- [PE5PVB — v3.0, release notes (Dec 23, 2026)](https://github.com/PE5PVB/TEF6686_ESP32/releases/tag/v300)
- [Radio World — FMDX.org releases firmware 3.0 for TEF6686 receivers (Dec 23, 2026)](https://www.radioworld.com/tech-and-gear/products/fmdx-org-releases-firmware-3-0-for-tef6686-receivers)
- [SWLing Post — Major firmware update for DP-666 radios (December 2026)](https://swling.com/blog/2026/12/major-firmware-update-for-dp-666-radios/)
- [TEF6686_ESP32 wiki](https://github.com/PE5PVB/TEF6686_ESP32/wiki)
- [PE5PVB — discussion #885](https://github.com/PE5PVB/TEF6686_ESP32/discussions/885)
- [PE5PVB — sturdier DP-666 keypad (Nov 11, 2026)](https://github.com/PE5PVB/TEF6686_ESP32/commit/9fadf460892f28f15f4c542a1d6129735b5f1d0d)
- [PE5PVB — tuner detection fix (Nov 13, 2026)](https://github.com/PE5PVB/TEF6686_ESP32/commit/6d90a22cefae3f7c9a248cad9f77dc0592b3555d)
- [PE5PVB v2.10 — fm-dx-webserver compatibility](https://newreleases.io/project/github/PE5PVB/TEF6686_ESP32/release/v2.10)
