# First steps in 5 minutes

From the charger to your first saved station. The buttons and menus are those of Megatron Mod17, the firmware described in DEEPELEC's manual. On the official firmware, some buttons work differently: see [Using the official firmware](oficial.md). To find out which firmware your radio has, see [Which firmware is on my radio?](#inicio--which-firmware-is-on-my-radio)

## The seven steps

1. **Charge the battery.** Use the USB-C port with a 5 V charger of at least 1 A. The radio charges at 5 W at most, without fast charging, and the manual recommends charging with it turned off. The LED above the port is red while charging and changes color when done: green, according to the manual; blue, in the board’s V2.5.3 schematic.
2. **Fit the antenna.** Screw the telescopic antenna onto the SMA connector on top of the radio. For long and medium wave, an external antenna makes more difference, because the radio has no internal antenna for those bands (see [Comparison with other radios](comparacao.md)). (manual)
3. **Turn it on.** Move the main switch, on the bottom of the radio, to ON: in OFF it disconnects the battery, and the manual asks you to leave it there when the radio will sit unused for a long time. Then a short press on POWER turns the radio on and off. (manual)
4. **Pick a band and tune.** A short press on BAND switches between LW, MW, SW, FML (OIRT) and FM. Turn the TUNING knob to change the frequency: a short press on the knob changes the step, and a long press locks or unlocks it. You can also type the frequency on the keypad and confirm with Enter. (manual)
5. **Set it up for Brazil.** A long press on MODE opens the menu. The three settings that matter most are FM deemphasis at 50 µs, Set low band edge at 76.1 MHz, to get extended FM, and MW default stepsize at 10 kHz. The full list, with the rules behind each one, is in [Setup for Brazil](brasil.md).
6. **Save a station.** With the station tuned, press MODE until MEM is highlighted and press the TUNING knob: MEM turns red. Pick a slot (red numbers already hold a station; green ones are free) and press the knob again. (manual)
7. **Before changing the firmware, back up.** Flashing another firmware can erase presets and settings. The steps are in [Backup and flashing](backup.md).

## If something doesn't work

- **Radio won't turn on, silent speaker, loose antenna:** see [Common problems](problemas.md), with the assistant that walks you through the steps.
- **A message on the screen:** type what you see in [Screen messages and codes](codigos.md).
- **An unfamiliar term:** see the [Glossary](glossario.md).

## Sources

- [DP-666 Megatron Mod17 manual](https://www.deepelec.com/files/dp-666/DP-666_UM_EN_Megatron_Mod17.pdf)
