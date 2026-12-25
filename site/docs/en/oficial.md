# Using the official firmware

Buttons, keypad, reception modes, spectrum, memory channels, the DX scanner and the logbook of PE5PVB’s official firmware. The full menu is in [Radio settings](#ajustes--oficial). It is based on the code of v3.0.0, released on December 23, 2026, and on the [project wiki](https://github.com/PE5PVB/TEF6686_ESP32/wiki). Where the two differ, the guide follows the code and says so. For Megatron, see [Using the radio](uso.md).

!!! note "v3.0 or v2.20?"
    The package on DEEPELEC’s site is still v2.20.8, and many radios run it. v3.0 comes from PE5PVB’s releases page, with a ready-made build for the DP-66X. What only exists from it on carries **v3.0** in its name or text. To find out your version, look at the startup screen or at the About item in the menu. How to flash it is in [Firmware](firmwares.md).

This guide read the v3.0 code, but nobody here has tested every feature on a DP-666. The firmware comes without warranty, the wiki is still incomplete, according to its own author, and whoever flashes it takes the risk.

## What the official firmware does

- **Bands in v2.20:** FM from 65 to 108 MHz and AM from 144 kHz to 27 MHz.
- **Bands in v3.0:** the same, plus VHF from 108 to 327 MHz, and AM from 5 kHz to 32.7 MHz. NXP only specifies the tuner from 144 kHz to 27 MHz, so expect less sensitivity outside that range.
- **Modes in v3.0:** besides AM and FM, SSB (USB and LSB), CW, synchronous AM (SAM) and narrow FM, with decoders for Morse, RTTY and PSK31.
- **Connections:** RDS Spy, XDR-GTK, fm-dx-webserver and StationList over Wi-Fi (see [Computer and connectivity](computador.md)).
- **Features:** almost all of RDS, with an advanced RDS screen; automatic and manual search; squelch; battery, S-meter and modulation meter on the screen; themes; 23 languages; automatic switching to the alternative frequency (AF); 99 memory channels; and a station log (logbook).
- **FMSI stereo improvement:** up to v2.20, it only existed on the TEF6687 and TEF6689 chips. v3.0 turns it on in all of them, including the DP-666’s TEF6686.
- **Not on the DP-666:** the full RDS search (FullSearch RDS), which needs a version 205 tuner. The DP-666 has a V102.

## Buttons

A long press means holding for 1 second. The encoder is the TUNING knob.

| Button | Short press | Long press |
| --- | --- | --- |
| BAND | Changes the band. On the AF and statistics screens, goes back to advanced RDS; in advanced RDS, exits it. | In FM, opens advanced RDS and, from inside it, the AF screen. On the other bands, turns on the screensaver right away. |
| MODE | Cycles through MAN, AUTO and MEM. In the menu, exits. On the AF screen, turns the pages. | Opens the menu. |
| BW | Opens the bandwidth selector and, in v3.0, the mode selector. | In FM, toggles between forced mono and automatic stereo. On the other bands, opens the selector. |
| Encoder | In MAN, changes the step. In MEM, enters memory-saving mode. | In FM, saves the station to the logbook. In SW, turns the search by meter bands on and off. In VHF, switches between 25 and 8.33 kHz channels. |

- **BAND held for 2.5 s:** runs the action chosen in "5 sec. bandbutton press": nothing, power off or screen off. Despite the name, the code uses 2.5 s.
- **With the screensaver on:** pressing BAND or turning the encoder only wakes the screen.
- **Games:** in v3.0, they are the last item of the menu. Up to v2.20, they are hidden: hold MODE for 3 s inside the menu.

### Two buttons together (v3.0)

| Buttons | Where | Effect |
| --- | --- | --- |
| MODE + BAND, held for 1.5 s | any band | locks the controls, and the screen shows LOCK; the same gesture unlocks them |
| BW + MODE | any band | opens the [spectrum](#oficial--spectrum-v30) of the band |
| BW + BAND | FM | opens the spectrum of the station’s MPX signal |
| BW + BAND | SW | opens the band grid, from 160 to 11 meters |

### Taps on the screen

- **Frequency:** opens the on-screen keypad.
- **Bandwidth:** opens the selector.
- **MAN, AUTO and MEM, on the left:** changes the tuning mode.
- **iMS and EQ, on the right:** turn these filters on and off in FM. In v3.0’s AM, the same spot holds noise reduction (NR).
- **Battery:** cycles through icon, voltage and percentage.
- **Meter band label, in SW:** opens the band grid (v3.0).

!!! note "Where the wiki is out of date"
    The wiki’s home page swaps the BW presses and says that a long press on the encoder toggles iMS and EQ. In the current code, a short BW press opens the bandwidth, a long one toggles mono and stereo, and a long press on the encoder saves to the logbook, as the logbook page itself describes.

## Physical keypad

The DP-666 keypad works in the official firmware when it was compiled for this radio. The wiki doesn’t describe the keys; these come from the v3.0.0 code.

- **Enter a frequency:** type the digits and press Enter. DX deletes the last digit, the only function of that key here.
- **A number that fits more than one band:** the screen asks which one. Choose by the line number or with the knob, and confirm with Enter.
- **In MEM mode:** the digits go to the memory channel in that position. A 0 on its own goes back to the previous channel.
- **In VHF (v3.0):** you can type the channel the way it is spoken. For example, 118.02 goes to 118.025 MHz.

## Modes and filters

In v3.0, a short BW press opens a screen with the filters, the modes and the options of each mode. Turn to choose, press to select and go to OK to save; MODE leaves without saving.

| Mode | To hear | Where |
| --- | --- | --- |
| AM | medium wave and shortwave stations, aviation | all but FM |
| SAM | AM stations with fading; it locks on the carrier and lets you pick the cleaner side of the signal | all but FM |
| USB and LSB | amateur radio and services in SSB | SW and VHF |
| CW | Morse code, with the text on the screen | SW and VHF |
| RTTY and PSK | amateur radio digital text; PSK31 only in SW | SW and VHF |
| NFM | narrow FM: amateur radio and services on VHF | SW and VHF |

- **AM filters:** 14 widths, from 1.8 to 17 kHz. In v2.20 there are four: 3, 4, 6 and 8 kHz.
- **FM filters:** the widths of v2.20, from 56 to 311 kHz, plus five narrow ones, from 28 to 48 kHz, to separate stations packed together.
- **Fine tuning:** in SSB and CW, a short press on the encoder goes through 100 Hz, 10 Hz, 1 kHz and the larger steps. In FM, v3.0 gained a 1 kHz step.
- **Which side to use:** by amateur radio convention, LSB below 10 MHz and USB above. Aviation and other services use USB on any frequency.
- **AGC slow and AGC fast:** they show up in SSB, but the code only applies them to V205 tuners. The DP-666 has a V102.

## Your first SSB session (v3.0)

1. **Antenna.** Extend the telescopic one and, if you can, clip a few meters of wire to it, near a window and away from chargers and LED lamps. How to set up the wire is in [Antennas](#antenas--plain-wire).
2. **Test the antenna on a time signal.** With BAND on SW, type the frequency and press Enter, in AM mode. In Brazil, use 10000 kHz: the National Observatory, in Rio, transmits the time there, with voice and beeps. Elsewhere, look for your nearest time station. If it comes through, even weak, the antenna will do.
3. **Choose the band by the clock.** At night and early in the morning, start at 7100 kHz (40 meters). By day, at 14200 kHz (20 meters).
4. **Change the mode.** Press BW and choose LSB on 40 and 80 meters, or USB from 20 meters up. Select the 2.7 kHz filter and go to OK.
5. **Look for a voice.** Turn 1 kHz at a time. An SSB voice off its spot sounds garbled, like a duck: that is the sign that you found someone.
6. **Fine-tune.** Press the encoder until the step is 100 Hz and turn slowly until the voice sounds natural. Finish with the 10 Hz step.
7. **Save it.** In MEM, v3.0 stores the frequency and the mode.

The bands used in Brazil, and what else there is to hear, are in [Setup for Brazil](#brasil--shortwave-aviation-and-amateur-radio).

## Shortwave (v3.0)

- **Band grid:** BW + BAND shows the bands from 160 to 11 meters. Pick one and the radio goes back to the last frequency used in it.
- **Station name:** download the EiBi schedule once, in AM settings → Download EiBi schedule, with Wi-Fi on. From then on, the radio shows who is on the air on that frequency, with time, country, language and target area. It needs the right time.
- **Band limits:** the firmware uses those of ITU Region 1 (Europe and Africa). In Brazil, the 40-meter amateur band goes up to 7300 kHz and the 80-meter one up to 4000 kHz; the grid stops earlier. Manual tuning goes anywhere.

## VHF (v3.0)

From 108 to 327 MHz, right above the FM band. If BAND doesn’t reach it, add VHF in Main settings → Select AM Band.

- **Aviation:** from 108.1 to 137 MHz, the radio switches to AM on its own, in 8.33 kHz channels. A long press on the encoder picks between 25 kHz channels, used in most of the world, and 8.33 kHz channels, used in Europe. This switch only exists with Region set to Europe.
- **Above 137 MHz:** the radio switches to NFM. In both parts, you can change the mode with BW. Above 210.3 MHz, the code warns that the tuner’s coverage has gaps.
- **What to expect:** the chip was made for FM broadcasting, and the DP-666 input has no filters for these bands. There are no published sensitivity tests on the DP-666 yet.

What there is to hear in Brazil, and what the law says, is in [Setup for Brazil](#brasil--shortwave-aviation-and-amateur-radio).

## Spectrum (v3.0)

BW + MODE sweeps the band and draws the level of each frequency.

| Control | In the spectrum |
| --- | --- |
| Encoder | tunes; press to change the zoom, hold to keep the peaks |
| BW | sweeps again; hold to sweep nonstop |
| BAND | changes the band; hold to switch between automatic and fixed scale, from 0 to 80 dBµV |
| MODE | closes |

- **During the DX scan:** the plot appears on its own. Gray marks a memory channel, yellow a signal and green a confirmed PI.
- **MPX (BW + BAND, in FM):** shows what the station transmits besides the sound, such as the stereo pilot and RDS.

## RDS

- **AF screen:** turn to choose an alternative frequency and press to go to it; hold to go back to the first one.
- **Station logo (v3.0):** the radio receives RDS2 images. When there is one, the first press on BW shows the logo full screen, and the second opens the selector. It only works with stations that transmit RDS2.

## Powering on while holding

| Buttons | Effect |
| --- | --- |
| BW | reverses the encoder direction |
| MODE | rotates the screen 180° |
| BAND | calibrates the analog meter, only on builds that have one |
| Encoder | toggles between the standard and the optical encoder |
| BW + MODE | calibrates touch |
| BW + BAND | inverts the screen colors |
| MODE + encoder | changes the panel type (ARS or standard), for when the menu becomes unreadable |
| BW + encoder | restores the factory defaults |

!!! danger "The factory reset erases the memory channels and the logbook"
    Restoring with BW + encoder also empties the 99 memory channels and recreates an empty logbook. Make a [backup](backup.md) first.

- **From the menu:** these settings are also in Main settings → Device settings, which the wiki doesn’t show yet. In v2.20.12, the rotated screen and the touch calibration are in Display settings → Screen settings.
- **Compiled for the DP-666:** with the `DEEPELEC_DP_66X` option, the factory defaults already come with the Portable touch model, the screen rotated, the encoder reversed and the colors not inverted. The step-by-step is in [Backup and flashing](backup.md).

## Memory channels

- **Capacity:** 99 positions, each one on any band: FM, OIRT, LW, MW, SW and, in v3.0, VHF. In SW and VHF, v3.0 also saves the mode.
- **Save:** tune in the station, press MODE until MEM appears and press the encoder (MEM turns red). Turn to the position: a red number means the position is taken, green means free. Press the encoder again to save.
- **Skip a position:** with MEM red, pick the position and press BAND. The code saves frequency 0 there, the value the firmware uses for positions that should be skipped.
- **Auto memory:** fills the memory channels on its own, across a frequency range and a range of positions. You can save only stations with RDS, avoid repeated PIs (Off, Range or Full), adjust the sensitivity and clear the memory channels. The wiki only mentions the function; the options come from the code.

## DX scanner

It has existed since v2.10 and lives in FM DX Options. It looks for DX on empty frequencies, scanning the band or going through the memory channels.

- **Start DX scanning:** starts the scan. Outside the menu, press MODE until MEM appears, then BAND. While scanning, MEM blinks.
- **Start and Stop memory channel:** first and last memory channel of the range. Only FM and OIRT channels are included.
- **Wait time:** how long the radio stays on each frequency before moving on, starting at 0.5 s.
- **Memory channels:** with Only, it goes only through the channels of the range. With Exclude, it scans the band and skips the frequencies saved in the range. The band scanned is that of the first channel of the range: if it is OIRT, the scan is on OIRT.
- **Auto cancel scan:** Off never stops; Correct PI stops when it decodes a correct PI; Signal stops when it finds a signal, using the threshold from FM settings → Scan sensitivity.
- **Mute audio while scanning:** mutes the audio during the scan.
- **Stop (v3.0):** hold BW. MODE only hides the spectrum plot, and the scan goes on.
- **Not in the wiki:** Autologger, which automatically saves to the logbook the stations where the radio decoded a correct PI during the scan; Wait time only on signal; and Clear logbook.

## Logbook

It has existed since v2.20.

- **Log:** on FM, hold the encoder for more than 1 s. With audio feedback on, the radio beeps. If storage runs out, the screen warns you.
- **Read it on a computer:** in a browser, at the radio’s IP address or at http://tef.local, or over the USB cable, with the `L` command, which returns the logbook as CSV. The step-by-step is in [Computer and connectivity](#computador--logbook-memory-channels-and-time).
- **Erase it:** FM DX Options → Clear logbook.
- **When moving to v3.0:** it keeps the logbook in another place in the flash, so it starts empty. Download the CSV first.

## Full menu

<!-- On the site, this section becomes a pointer to Radio settings. The list stays here because it feeds the settings explorer: the name used by the wiki and the "Not in the wiki" mark come from it. -->

Each option appears with its English menu name, the same one the wiki uses. The values come from the wiki and were checked against the code of v3.0.0. "Not in the wiki" marks options the wiki doesn’t describe. The order of each list, the steps and the factory defaults are in [Radio settings](#ajustes).

### Main settings

| Option | Values | What it does |
| --- | --- | --- |
| Device settings | submenu | Not in the wiki. Model (Base, Portable or Portable touch), encoder direction, optical encoder, inverted colors, rotated screen, ARS panel, analog meter, touch calibration, factory reset, SPI speed and About. On the DP-666, use Portable touch and calibrate touch. |
| Stop screen wake on tune | On, Off | On keeps the screensaver active while you tune. |
| Auto Power off | Off, 15, 30, 60 or 90 min | Puts the tuner, the screen and the processor on standby after the idle time. |
| Use squelch | Off, On, Auto, Fixed | On uses the squelch knob, which the DP-666 has (SQL). Auto controls the squelch on its own. Fixed, from v3.0, uses a level chosen in the menu. |
| FM AGC | 84 to 92 dBµV | Threshold of the automatic gain control on FM. |
| AM AGC | 94 to 102 dBµV | The same, on AM. |
| Select FM Band | FM and OIRT, together or separately, or none | Which FM bands BAND cycles through. |
| Select AM Band | LW, MW, SW and, in v3.0, VHF, together or separately, or none | Which of these bands BAND cycles through. |
| 5 sec. bandbutton press | power off, screen off, nothing | Action for holding BAND, which in the code triggers at 2.5 s. |
| Region | Europe, USA DB, USA, Canada | Adapts RDS to the region. In the US and Canada, it shows the stations’ call signs. In Brazil, use Europe. Up to v2.20, it is in RDS settings. |
| Dynamic SPI speed | Default, 10 to 60 MHz, Auto | Speed of the link to the screen, adjustable to avoid noise caused by it. The wiki recommends Auto. |

### Audio settings

| Option | Values | What it does |
| --- | --- | --- |
| Set volume | −10 to +10 dB | Default volume. On radios with a volume knob, such as the DP-666, leave it at 0 dB. |
| Audio feedback | Off, On, On + morse | Navigation sounds designed for blind and low-vision users. With On + morse, numbers and letters also play in Morse code. It includes the band edge beep and the logbook beep, which the wiki calls Beep at band edge. |
| Audio output | Stereo, MPX | MPX sends mono audio on the left channel and the full MPX signal on the right, to analyze RDS and stereo. |
| Stereo separation threshold | Off, 30 to 60 dBµV | Below this signal level, the radio reduces stereo separation, which improves reception on the TEF6686. |
| High cut corner frequency | 1500 to 7000 Hz | Frequency above which treble is reduced when the threshold is reached. |
| High cut threshold | Off, 20 to 60 dBµV | Below this signal level, the treble cut kicks in. |
| FM deemphasis | Off, 50, 75 µs | The wiki says 75 µs in the Americas and 50 µs in the rest of the world, but Brazil uses 50 µs (see [Setup for Brazil](brasil.md)). |
| PI squelch | On, Off | Not in the wiki. Only in v3.0. |

### Display settings

| Option | Values | What it does |
| --- | --- | --- |
| Language | list | Menu language, among 23. |
| Display brightness | 1 to 100% | Screen brightness. |
| Audio level meter | On, Off | Turn it off to reduce screen interference with a weak signal. |
| Screensaver | Off, 3, 10, 30 or 60 s | Idle time before the screensaver. |
| Screensaver options | screen off; 1%, 25% or 50% brightness | How the screen looks in the screensaver. |
| Battery options | Off, voltage, percentage | How the battery is shown. |
| Signalmeter unit | dBµV, dBf, dBm | Unit of the signal meter. |
| Show clock | On, Off | Shows the clock when the time is available. |
| Theme | 17 themes | Color theme. The default is Essence, and Whiteout is the only light theme. DEEPELEC’s v2.20.8 package has 14: Aurora, Ember and Glacier came later. In v3.0, Theme editor keeps up to 3 themes of yours. |
| Frequency font | 5 fonts | Not in the wiki. Font of the large numbers. |
| Screen settings | submenu | Not in the wiki. Only up to v2.20. Frequency font, screen rotated 180°, frequency keypad and touch calibration. |

### RDS settings

| Option | Values | What it does |
| --- | --- | --- |
| Show RDS errors | Off, Small, Large | Error limit accepted when decoding RDS. |
| EON TA switch and Show raw RT | On, Off | Not in the wiki. Only in v3.0. |
| Show underscore in RDS | On, Off, PS only | Replaces spaces with underscores in PS and RT. |
| RDS filter | On, Off | Turns on a buffered filter in RDS decoding. |
| Show PI errors | On, Off | Shows errors in the PI code when the signal is weak. |
| Use AF | Off, On with REG, On without REG | Automatic switching to the alternative frequency, to keep reception. |
| Auto sort AF | On, Off | Sorts the AF list by frequency. |
| RT buffering, Fast PS and Show long PS | Fast PS: Off, Initial or Always | Not in the wiki. The first two also exist on Megatron. In v3.0, Show raw RT replaces RT buffering, with the opposite meaning. |

### FM settings

| Option | Values | What it does |
| --- | --- | --- |
| Converter offset | 0 (no converter) or 200 to 2400 MHz | Only for those using an external RF converter. |
| Low and High band edge | 65 to 107.9 MHz; 66 to 108 MHz | Limits of the FM band. In v3.0, they go from 46 to 327.1 MHz. |
| Level offset | −25 to +15 dB | Compensates for signal loss or gain before the radio. |
| Low level threshold | −15 to +30 dBµV | Not in the wiki. |
| Softmute FM | On, Off | Lowers the volume when it detects hiss. |
| FM Noise blanker | Off, 50 to 150% | Reduces noise interference. |
| FM default stepsize | 50, 100 or 200 kHz | Not in the wiki. Encoder step on FM. |
| FMSI stereo improvement | On, Off | Up to v2.20, it only works on the TEF6687 and TEF6689. In v3.0, it also acts on the DP-666. |
| Scan sensitivity | 1 to 30 | Sensitivity of the automatic search. |

### AM settings

| Option | Values | What it does |
| --- | --- | --- |
| Softmute AM | On, Off | Lowers the volume when it detects hiss. |
| AM Noise blanker | Off, 50 to 150% | Reduces noise interference. |
| AM RF Level offset | −41 to +15 dB | Not in the wiki. |
| Show SW wavelength | On, Off | Not in the wiki. |
| CoChannel Detector and its threshold | Off or 50 to 150%; 1 to 15 | Not in the wiki. |
| AM Antenna gain | Off, 6 to 36 dB | Gain of an active SW antenna, to avoid overload. |
| LW/MW default stepsize | 9, 10 kHz | Medium wave step. In the Americas, 10 kHz. Up to v2.20, the name is MW default stepsize. |
| Scan sensitivity | 1 to 30 | Sensitivity of the automatic search. |
| Download EiBi schedule | action | Not in the wiki. Only in v3.0. |

### Connectivity & clock

| Option | Values | What it does |
| --- | --- | --- |
| USB mode | XDRGTK, RDS Spy | USB port mode, already set to each program’s speed. |
| Wi-Fi | On, Off | Turns Wi-Fi on. |
| Configure Wi-Fi | wizard | Connects the radio to a network. It only works with 2.4 GHz networks. |
| Stationlist client IP and ID | 1 to 254; 1 to 10 | Not in the wiki. According to the code, the last number of the IP address of the computer with StationList and this radio’s number. |
| Mute screen on XDRGTK connection | On, Off | Not in the wiki. |
| Set NTP time offset | time zone relative to GMT | Time zone applied to the time coming from the internet. |
| Auto DST on NTP time | On, Off | Automatic daylight saving time. The wiki treats the time zone and daylight saving as a single item. |
| Clock mode | 12 h, 24 h | Not in the wiki. |
| PI locked CT sync | On, Off | Ties setting the time from RDS (CT) to the received PI code, for more accuracy. |

### FM DX Options, Auto memory and Games

- **FM DX Options:** see [DX scanner](#oficial--dx-scanner) and [Logbook](#oficial--logbook), above.
- **Auto memory:** see [Memory channels](#oficial--memory-channels), above.
- **Games:** a menu item since v3.0. About moved to Device settings.

## Homemade builds

It doesn’t apply to the DP-666, but it is in the wiki for those who build their own receiver:

- **Analog meter:** from IO27, a 1 kΩ resistor and a 5 kΩ trimpot in series to the meter. To calibrate, power on the radio holding BAND.
- **TEF668x crystal:** the voltage on IO15, set by a resistor divider, tells the firmware which crystal the board uses: 0 V for 9.216 MHz, 1 V for 12 MHz, 2 V for 55.466 MHz and between 2 V and 3.3 V for 4 MHz.

## Sources

- [PE5PVB — TEF6686_ESP32 releases, with v3.0 and its notes](https://github.com/PE5PVB/TEF6686_ESP32/releases)
- [Radio World — FMDX.org releases firmware 3.0 for TEF6686 receivers (December 23, 2026)](https://www.radioworld.com/tech-and-gear/products/fmdx-org-releases-firmware-3-0-for-tef6686-receivers)
- [PPE, National Observatory on 10 MHz (Shortwave DXer, 2014)](https://shortwavedxer.blogspot.com/2014/03/ppe-observatorio-nacional.html)
- [ShortwaveHQ — stations in the B-26 schedule, with PPE](https://hqshortwaveradio.com/stations/)
- [4X4XM — the amateur HF bands, by day and by night](https://www.qsl.net/4x4xm/HF-Bands/Radio-Amateurs-HF-Bands-Charactaristics.htm)
- [SWLing Post — Major firmware update for DP-666 radios (December 2026)](https://swling.com/blog/2026/12/major-firmware-update-for-dp-666-radios/)
- [TEF6686_ESP32 wiki — home page](https://github.com/PE5PVB/TEF6686_ESP32/wiki)
- [Wiki — Menu options explained](https://github.com/PE5PVB/TEF6686_ESP32/wiki/Menu-options-explained)
- [Wiki — How to use the FM DX scanner](https://github.com/PE5PVB/TEF6686_ESP32/wiki/How-to-use-the-FM-DX-scanner)
- [Wiki — How to use memory channels](https://github.com/PE5PVB/TEF6686_ESP32/wiki/How-to-use-memory-channels)
- [Wiki — How to use the logbook](https://github.com/PE5PVB/TEF6686_ESP32/wiki/How-to-use-the-logbook)
- [Wiki — Using the software](https://github.com/PE5PVB/TEF6686_ESP32/wiki/Using-the-software)
- [PE5PVB — TEF6686_ESP32.ino: buttons, combinations and factory defaults](https://github.com/PE5PVB/TEF6686_ESP32/blob/main/TEF6686_ESP32.ino)
- [PE5PVB — gui.cpp: menu structure](https://github.com/PE5PVB/TEF6686_ESP32/blob/main/src/gui.cpp)
- [PE5PVB — language.h: menu names in every language](https://github.com/PE5PVB/TEF6686_ESP32/blob/main/src/language.h)
- [PE5PVB — audiocues.h: audio feedback and Morse](https://github.com/PE5PVB/TEF6686_ESP32/blob/main/src/audiocues.h)
