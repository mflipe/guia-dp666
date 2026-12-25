# Common problems

Problems acknowledged by DEEPELEC, reported by the community or anticipated in the firmware code. Pick what is happening and follow the steps, from the simplest to the most involved. Before any repair or reflash, make a [full backup](backup.md). If a message or code showed up on the screen, see what it means in [Screen messages and codes](codigos.md).

## Screen stuck on "Tuner: !None!"

The startup screen shows the logo and the firmware version and, in red, "Tuner: !None!". Sometimes the radio restarts on its own, in the middle of use, and stops on this screen.

<!--DIAGRAM:boot-->

- **What it means:** the processor loaded the firmware, but couldn’t talk to the TEF6686 tuner. Without it, the radio receives nothing, and the firmware stops on this screen on purpose.
- **Startup markers (base code):** the first one (yellow) shows that the tuner startup was attempted; the second (red), that it didn’t respond; the third would be Wi-Fi.
- **Likely cause:** a power drop or fluctuation while the firmware loads the chip leaves the tuner stuck. A low battery without warning, with Wi-Fi on for hours, is a typical scenario, because Wi-Fi prevents the battery reading and causes current spikes.
- **The official firmware’s fix:** since Nov 13, 2026, the official code forces the chip to restart in this case. Mod17 doesn’t have this fix.
- **Don’t do a factory reset (BW + TUNING):** the problem isn’t in the settings, and the settings would be lost.

Steps, in order:

1. Turn it off with POWER, unplug the USB cable, set the main switch to OFF and wait 1 to 2 minutes. Set the switch back to ON and turn it on without pressing anything during startup. POWER already cuts the board’s power; unplugging the cable also turns off the USB-serial bridge, which the cable powers, and the switch at OFF keeps the radio from turning back on too early.
2. If it happens again, charge the radio while off for about 1 hour and repeat step 1.
3. If it continues after 2 or 3 tries, the fault is probably in the hardware (soldering, power or the tuner’s crystal). Contact the seller or DEEPELEC and don’t open the radio while under warranty.

To prevent it, set Wi-Fi auto disconnect to After time sync or leave Wi-Fi off when you are not using it.

## Startup and firmware

- **The radio won’t turn on:** check in this order. The main switch, at the bottom, at ON: at OFF, POWER does nothing. A press on POWER, which cuts and restores the power even when the radio is frozen. The battery: charge it for 1 hour, with an ordinary 5 V charger and another cable; the LED near the USB port stays red while charging. If the radio was turned off from the menu or by the timer, it is on standby: turn the knob, on the official firmware, or press BW, on Megatron. If there is sound and the screen is dark, it is the screensaver: turn the knob. No LED and no sound after all that, talk to the seller.
- **The update won’t flash over USB:** enter flashing mode by holding BOOT while powering on and install the CH340 driver on Windows. There is an unconfirmed report that the USB port of early units can’t be used for updates.
- **Settings disappeared after an update:** that is expected. Megatron updates reset the settings, require a new touch calibration and, in some versions, a new Wi-Fi setup. From v2.20.8 to v3.0 of the official firmware, they should stay (see [Moving from v2.20 to v3.0](#backup--moving-from-v220-to-v30)).
- <!--SO:mod17-->**Radio in Chinese or without the advanced options:** change the language in 显示设置 → 语言 → English. For advanced mode, with the language set to Chinese, turn on 高级模式 in 主要设置 → 系统使用模式 and switch back to English.
- <!--SO:oficial-->**Upside-down screen, swapped colors or reversed knob after flashing:** the firmware was compiled without the DP-66X defaults. Turn the radio off and on while holding MODE, to rotate the screen; BW + BAND, for the colors; BW, for the knob direction; or BW + MODE, to calibrate touch. Do one at a time and check that the model is Portable touch.
- <!--SO:oficial-->**Stuck at startup or misbehaving after moving to v3.0:** the memory map changed, and the author warns that flashing only the firmware file isn’t enough. Flash the complete package, with bootloader, partitions and firmware (see [Backup and flashing](backup.md)).
- **Occasional encoder error at startup:** in one reported case, the encoder’s solder joints were touching the contacts on the back of the screen. The owner fixed it with a small piece of insulating plastic between them ([report with photos](https://wijnants.info/fmdx/august-4-2025-deepelec-dp-666-novice-hurdles-part-2/)); opening the case takes a 0.7 mm hex key. Under warranty, talk to the seller or DEEPELEC first.

## Audio

- **Speaker silent after using headphones:** in some batches, the internal contact of the headphone jack (PJ-3270) that reconnects the speaker fails. DEEPELEC suggests opening the radio and cleaning contacts PIN6 and PIN2 ([why those two](#hardware--sound-path)). Under warranty, prefer contacting support. If the headphones work and the speaker doesn’t, this is the likely cause.
- **No sound even with a signal:** check the squelch (Use squelch at Off to test), mute (the icon on the screen and, on Megatron, key 0), VOLUME and Set volume at 0 dB.
- <!--SO:mod17-->**Mute with key 0 failing on Mod17:** the owner of a SPARKELEC clone reported it and went back to Mod16 because of it ([Blog or Die, Sep 7, 2025](https://www.blogordie.com/2025/09/upgrading-the-sparkelec-dp-666-firmware/)). The guide found no other case.
- **High-pitched hiss instead of audio:** Audio output is set to MPX, which delivers the raw multiplex signal. Switch back to Stereo.

## Squelch

- **Unstable or not responding on the SQL knob:** the potentiometer may have a bad contact. Use the tuning knob: Audio settings → Use squelch at On; Operation settings → Rotary adjust squelch at On; tap SQ on the screen and turn until the hiss goes away. On the official firmware v3.0, choose Fixed in Use squelch: the level is set in the menu, with no need for the knob.

## Reception

- **Sudden loss of signal and audio:** the internal antenna cable may have come loose from the SMA connector. The fix is to replace the IPEX1-SMA adapter or resolder the center wire.
- **Weak AM or only hiss on MW and LW:** the DP-666 has no internal antenna for these bands. Use an external wire or a loop on the SMA and test at night, away from electronics and chargers. The types that work are in [Antennas](antenas.md).
- **Whistles or noise on some FM frequencies:** interference from the screen. Use Dynamic SPI speed on Auto, still screen, screen off during searches and lower brightness. The official firmware once fixed SPI at 27 MHz to reduce this noise. On it, turning off the Audio level meter also helps with weak signals, and if you compile it yourself you can lower `SPI_FREQUENCY` if the noise shows up around 90 MHz.
- **Ghost stations near strong stations:** lower FM AGC to 87 or 84 dBµV. On AM, use AM ATT.
- **The radio jumps to another frequency on its own:** that is AF. Turn Use AF off for DX and scanning.
- <!--SO:oficial-->**Garbled voice in SSB (v3.0):** either the side is swapped, and you just switch between USB and LSB with BW, or the frequency is off by a few tens of hertz. Press the encoder until the step is 10 Hz and turn slowly until the voice sounds natural.
- **PS or RT with wrong characters:** set Fast PS to Initial or Off and RDS filter to On.

## Screen and touch

- <!--SO:mod17-->**Touch misaligned or failing:** redo the calibration in Operation settings → Touch calibration, which is required after installing the touch firmware. If it continues, try another Touch Type (Int33, Int27 or Polling).
- **Screen upside down or with inverted colors:** powering on while holding MODE rotates the screen; Invert screen color inverts the colors.
- <!--SO:oficial-->**On the official firmware:** calibrate touch by powering on the radio with BW + MODE or in Device settings (up to v2.20, Screen settings). Powering on with BW + BAND inverts the colors, and MODE + encoder changes the panel type when the menu becomes unreadable (see [Using the official firmware](oficial.md)).
- <!--SO:oficial-->**Nothing responds and the screen shows LOCK (v3.0):** the controls are locked. Hold MODE + BAND for 1.5 s.

## Clock, Wi-Fi and battery

- <!--SO:mod17-->**Time 8 hours ahead:** it is the default Chinese time zone. Change Set local time zone to your time zone (Brasília: GMT−03:00) and, with NTP working, leave RDS time sync at Off.
- **The battery indicator disappears:** a limitation of the ESP32 with Wi-Fi on. Set Wi-Fi auto disconnect to After time sync.
- **The time is lost with the main switch off:** it means the unit has no RTC. Sleep clock correction partly makes up for it.
- **Charging:** a 5 V charger of 1 A or more, 5 W at most, without fast charging, preferably with the radio off. Red LED while charging; at the end it changes color (green, according to the manual; blue, in schematic V2.5.3). Charging takes more than 5 hours and works with the main switch at OFF.

## Settings and memory channels

- **Settings don’t stay saved:** leave the menu with MODE ("PRESS MODE TO EXIT AND STORE") and, if Save/Discard appears, choose Save.
- **Memory channels erased all at once:** Delete stations empties the whole band and Auto search in Overwrite overwrites it. Only restoring a backup gets them back.
- <!--SO:oficial-->**Factory reset on the official firmware:** powering on the radio with BW + encoder restores the settings and also empties the 99 memory channels and the logbook.
- **The radio turns off on its own:** check Power Off timer, Low battery protect, an active receive plan or BAND held for 3 s with the Power off action.
- <!--SO:mod17-->**The radio turns on on its own:** check Power on timer and Using receive plan. mod14 fixed an automatic power-on that happened with no plan set up.

## Connecting to a computer

- **The computer doesn’t see the radio:** it is almost always the cable, which only charges. Swap it for a cable that carries data, try another USB port and check the CH340 driver in Device Manager. The step-by-step is in [Computer and connectivity](computador.md).
- **The program connects, but nothing arrives:** the USB port mode doesn’t match the program (XDRGTK for XDR-GTK and FM-DX Webserver; RDS Spy for RDS Spy), another program is already using the port, or the radio’s menu is open.
- **Over Wi-Fi, XDR-GTK won’t connect:** check that the network is 2.4 GHz, that the computer is on the same network, the radio’s IP address, port 7373 and the XDR-GTK password. The Windows firewall may block the connection.
- **No sound in FM-DX Webserver:** check that the chosen sound input is the cable’s and that the radio’s volume isn’t at minimum. Mono-only sound usually comes from the sound card.

## Clones

According to DEEPELEC, the 1:1 copy of the DP-666 uses the older board (V2.5, versus V2.5.3 on the original), is often poorly made, has touch that doesn’t work and ships without a Wi-Fi antenna. The SPARKELEC DP-666 copies the design and the name, has no RTC, seems to use older hardware and is advertised with screenshots copied from the original DP-666. Clones come with no after-sales guarantee. The logo on the startup screen doesn’t prove originality, because it is drawn by the firmware.

The [V2.0 manual distributed by Raddy](https://raddy-download.s3.amazonaws.com/Raddy_DP-666_User_Manual_EN-V2.0.pdf) is the same as the one in [SPARKELEC’s GitHub repository](https://github.com/SDRRADIO001/TEF6686_DP666), so treat that material as belonging to a clone.

## Sources

- [DEEPELEC — speaker with no sound](https://www.deepelec.com/dp-666-speaker-cannot-produce-any-sound)
- [DEEPELEC — adjusting SQ](https://www.deepelec.com/how-to-adjust-the-sq-value)
- [DEEPELEC — antenna connector repair](https://www.deepelec.com/how-to-repair-the-antenna-connector/)
- [DEEPELEC — clones](https://www.deepelec.com/2025/10/10/stay_away_from_cloned_products)
- [DEEPELEC DP-666](https://www.deepelec.com/en/dp-666/)
- [DP-666 Megatron Mod17 manual](https://www.deepelec.com/files/dp-666/DP-666_UM_EN_Megatron_Mod17.pdf)
- [PE5PVB — tuner detection fix](https://github.com/PE5PVB/TEF6686_ESP32/commit/6d90a22cefae3f7c9a248cad9f77dc0592b3555d)
- [PE5PVB — discussion #885](https://github.com/PE5PVB/TEF6686_ESP32/discussions/885)
- [PE5PVB — v3.0, release notes (Dec 23, 2026)](https://github.com/PE5PVB/TEF6686_ESP32/releases/tag/v300)
- [Blog or Die — changing the firmware on a SPARKELEC DP-666 and the Mod17 mute (Sep 7, 2025)](https://www.blogordie.com/2025/09/upgrading-the-sparkelec-dp-666-firmware/)
- [Blog or Die — DX-286 vs. DP-666](https://www.blogordie.com/?p=7848)
- [Guido Schotmans — the DP-666 taken apart and the encoder error (wijnants.info, August 4, 2025)](https://wijnants.info/fmdx/august-4-2025-deepelec-dp-666-novice-hurdles-part-2/)
