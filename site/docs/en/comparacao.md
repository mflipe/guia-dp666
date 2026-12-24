# Comparison with other TEF radios

The DP-666 is not the best at everything. For FM and RDS, it is among the best portables with the TEF6686 and has the best firmware support: the official firmware supports the DP-666 keys and, since December 2026, receives SSB and VHF; and there is Megatron, a keypad, touch, Wi-Fi and an RTC. Its weak spot is AM. With no internal antenna for LW and MW, it does well with an external wire, but falls well behind with the telescopic antenna.

## Alternatives

| Radio | Strength | Watch out for |
| --- | --- | --- |
| Qodosen DX-286 | the reference for portable AM and MW, with an internal ferrite antenna, LNA switch, attenuator and antenna switch | no SSB; very sensitive to indoor interference; according to one user, the display itself makes a whine that goes away when it is turned off |
| ATS125 | TEF6686 with ESP32 in an aluminum case, keypad and two-way Bluetooth (phone speaker and sending audio to headphones) | 2500 mAh battery |
| HamGeek NXP-NANO | TEF6686 with ESP32 in a pocket format, with an IPS touchscreen | little independent information available |
| TEF6686 in a metal case (several sellers) | sturdy | users report that the "with LNA" version isn’t worth the extra cost |
| Headless TEF Lite (FMDX.org) | STM32 with a version 205 TEF668X tuner on a 55×25 mm board, for FM DX from a computer or with fm-dx-webserver; the project recommends the TEF6687, which has the full RDS search | not portable, needs a computer |

## Side by side

| Feature | DP-666 | Qodosen DX-286 | ATS125 | HamGeek NXP-NANO | Headless TEF Lite |
| --- | --- | --- | --- | --- | --- |
| Tuner | TEF6686 | TEF6686 | TEF6686 | TEF6686 | version 205 TEF668X (TEF6687 recommended) |
| Processor | ESP32-WROOM-32U | — | ESP32-WROOM-32U | ESP32 | STM32F072 |
| Screen | 2.8", 320×240, IPS, resistive touch | LCD | 2.4", 320×240, IPS, resistive touch | 2.4", IPS, touch | no screen: uses the computer |
| Battery | 5000 mAh, internal | 18650, replaceable | 2500 mAh | 2000 mAh | no battery: runs off USB |
| Internal MW antenna | no | yes | — | — | no: one AM/FM antenna input |
| External antenna | SMA | yes | 3.5 mm input | — | one AM/FM input |
| Bluetooth audio | no | — | yes, both ways | — | no |
| SSB | yes, with the official firmware v3.0 | no | — | — | — |

"—": the source consulted doesn't say.

## Prices

Ranges seen in listings in a search on December 6, 2026. Prices change often, vary a lot between shops and may be out of date in the search engine. Check with the shop before buying.

| Radio | Prices seen | Where |
| --- | --- | --- |
| DP-666 | about US$78 to 85, €74 to 79 and £64 | eBay |
| DP-666 | C$149, plus C$14 shipping | Fruugo Canada |
| Qodosen DX-286 | US$166 to 179 | Desertcart and Newegg |
| ATS125 | €129, plus €7.49 shipping | Fruugo Ireland |
| HamGeek NXP-NANO | €112.18 | Passion Radio |
| TEF6686 in a metal case | about US$60 | eBay |
| Headless TEF Lite | about €50, plus shipping: the price expected at launch, on May 21, 2025; the current one was not checked | DXC.cz, the shop FMDX.org points to |

## Summary by use

- **FM and RDS day to day and for DX:** DP-666.
- **Portable AM without an external antenna:** DX-286.
- **Bluetooth audio:** ATS125.
- **Fixed FM-DX, from a computer or over the internet:** Headless TEF Lite with fm-dx-webserver.
- **SSB (amateur and utility):** the DP-666, with the [official firmware v3.0](firmwares.md). According to the project, so do the TEF6686 radios that already ran PE5PVB’s firmware. There is no published comparison yet with radios built for SSB, such as the Tecsun PL-330.
- **Avoid clones** such as the "Sparkelec DP-666" (see [Clones](#ajuda--clones), under Common problems).

## Sources

- [Blog or Die — DX-286 vs. DP-666](https://www.blogordie.com/?p=7848)
- [Blog or Die — comparison of two TEF6686 radios](https://www.blogordie.com/?p=7748)
- [Qodosen DX-286](https://thewearify.com/?p=166272)
- [ATS125](https://www.fruugo.ie/upgrade-ats125-esp32-65-108mhz-portable-radio-receiver-fmswmwlw-with-nxp-tef6686-chip-dual-mode/p-417769892-881101664)
- [HamGeek NXP-NANO](https://www.passion-radio.com/emergency-radio/97430-3115.html)
- [MediaSpy — The TEF Gang](https://forums.mediaspy.org/t/the-tef-gang/24674?page=13)
- [MediaSpy — The TEF Gang, on the LNA version](https://forums.mediaspy.org/t/the-tef-gang/24674?page=8)
- [FMDX.org — Headless TEF Lite (launch, May 21, 2025, with the expected price)](https://fmdx.org/articles/headless-tef-lite-release.php)
- [FMDX.org — Headless TEF Lite on GitHub (STM32F072, version 205 TEF668X)](https://github.com/FMDX-org/headless-tef-lite)
- [PE5PVB — v3.0, with SSB and FMSI on every chip (release notes)](https://github.com/PE5PVB/TEF6686_ESP32/releases/tag/v300)
- [Radio World — firmware 3.0 for TEF6686 receivers (Dec 23, 2026)](https://www.radioworld.com/tech-and-gear/products/fmdx-org-releases-firmware-3-0-for-tef6686-receivers)
- [SWLing Post — The Deepelec DP-666](https://swling.com/blog/2026/03/the-deepelec-dp-666-a-very-interesting-radio/)
- [SWLing Post — first impressions of the Qodosen DX-286 (18650 battery)](https://swling.com/blog/tag/qodosen-dx-286/)
- [SWLing Post — the DX-286 with talk radio; in the comments, a user reports noise from household devices on the telescopic antenna on MW and the display whine](https://swling.com/blog/2025/03/jeff-finds-that-the-qodosen-dx-286-struggles-with-talk-radio)
- [Newegg — Qodosen DX-286 (antenna switch, attenuator and amplifier switch)](https://www.newegg.com/p/0X6-0FA2-00651)
- [Desertcart — Qodosen DX-286 (LCD screen)](https://www.desertcart.us/products/727954196-dx-286-portable-short-wave-radio-am-fm-lw-sw)
- [Fruugo Canada — ATS125 (ESP32-WROOM-32U, 2.4" screen and antenna input)](https://www.fruugo.ca/ats125-esp32-65-108mhz-portable-radio-receiver-fmswmwlw-with-nxp-tef6686-chip-dual-mode-bluetooth-stereo/p-447603985)
- [Fruugo Canada — DP-666](https://www.fruugo.ca/dp-666-radio-high-sensitivity-tef6686-full-band-fm-am-lw-mw-sw-shortwave-esp32-rds-28-inch-ips-tou/p-418383175)
- [eBay — DP-666](https://www.ebay.de/itm/156900542345)
- [eBay — TEF6686 in a metal case](https://www.ebay.de/itm/267382832238)
- [FMDX.org — where to buy the Headless TEF Lite](https://fmdx.org/articles/newsletter-jul-aug-2025.php)
