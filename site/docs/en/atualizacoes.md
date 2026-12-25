# Updates

What changed in the guide and when each page was checked against the sources it cites. The full history, with every change, is in the [guide's repository](https://github.com/mflipe/guia-dp666/commits/main).

## Firmware versions covered

| Line | Version | Release date |
| --- | --- | --- |
| Megatron | 2.00.15 Mod17 | April 5, 2025 |
| Official, DEEPELEC package | v2.20.8 | February 21, 2026 |
| Official, code on GitHub | v3.0.0 | December 23, 2026 |

## Page checks

On December 6, 2026, every page was checked; on December 24, 2026, Using the official firmware was checked again, against the v3.0.0 code. Each page was checked, claim by claim, against the sources it cites: DEEPELEC's manuals and pages, the PE5PVB code, the schematics, Anatel's rules and each page's other sources. Anything wrong or imprecise was corrected, always with the source.

| Page | Checked | What changed |
| --- | --- | --- |
| [Home](index.md) | December 6, 2026 | The battery life now says it is DEEPELEC's figure. |
| [First steps](primeiros-passos.md) | December 6, 2026 | New page, with the steps from the Mod17 manual. |
| [Setup for Brazil](brasil.md) | December 6, 2026 | Resolution 721 moved to the past tense: since 2023, the bands are set in the Plan for Allocation, Assignment and Distribution of Bands (PDFF). The Anatel type approval search now has a date. Two links were replaced or marked as offline. |
| [Hardware](hardware.md) | December 6, 2026 | Clones described the way DEEPELEC describes them. Battery marked as the maker's figure. |
| [Using the radio](uso.md) | December 6, 2026 | Nothing. |
| [Radio settings](ajustes.md) | December 6, 2026 | Converter offset: 0 (no converter) or 200 to 2400 MHz on the official line; on Mod17, the same range as the base code, with the wiki’s difference noted. |
| [Computer and connectivity](computador.md) | December 6, 2026 | FM-DX Webserver also runs on macOS. |
| [Common problems](problemas.md) | December 6, 2026 | Clones: the 1:1 copy and the SPARKELEC DP-666 told apart, with only what DEEPELEC states. |
| [Screen messages and codes](codigos.md) | December 6, 2026 | "Release button when ready" left the official line in 2025 and is still in Mod17. |
| [Megatron vs. official](firmwares.md) | December 6, 2026 | Nothing. |
| [Using the official firmware](oficial.md) | December 24, 2026 | Rewritten for v3.0.0: SSB, VHF, spectrum, physical keypad, two-button shortcuts and the new menu. FMSI now applies to the DP-666. |
| [Hidden features of Mod17](mod17.md) | December 6, 2026 | Nothing. |
| [Backup and flashing](backup.md) | December 6, 2026 | Full list of the libraries needed to build the official line. |
| [Comparison with other radios](comparacao.md) | December 6, 2026 | Headless TEF Lite: version 205 TEF668X tuner, with the TEF6687 recommended. One offline source was replaced. The side-by-side table and the prices seen in listings were added. |
| [Antennas](antenas.md) | December 25, 2026 | New page, with its sources listed on it. The lengths are calculated, and the tests cited are other people’s. |
| [Lab](laboratorio.md) | December 6, 2026 | Web Serial also works in recent Firefox and Chrome for Android. |
| [Glossary](glossario.md) | December 6, 2026 | New page: the definitions repeat what the other pages already say, with the same sources. |
| [Sources](fontes.md) | December 6, 2026 | Broken links replaced or marked as offline. |

### What could not be checked again

These points stay in the guide with their origin marked, but were not reopened in this check:

- The internal strings, commands and changelog of the Mod17 package: the package file does not open here.
- That the Raddy manual is the same as the one in SPARKELEC’s repository: the [repository](https://github.com/SDRRADIO001/TEF6686_DP666) was found on December 24, 2026, with an instructions folder, but its files were not opened. The Raddy PDF was reopened on December 7, 2026: it is V2.0, for PE5PVB firmware 2.20, and it does not say who makes the radio.
- The board revision in the teardown photos on wijnants.info: it is not in the text of the post, only in the photos. The rest of the post was reopened on December 7, 2026.
- The current price of the Headless TEF Lite: the shop does not open from here. The price expected at launch stays.
- Anatel type approval: the last search was up to November 16, 2026.

### The official firmware v3.0, on December 24, 2026

- **What was read:** the v3.0.0 code (buttons, keypad, menus, factory defaults, bands, modes, filters and partitions), the release notes, the Radio World story and the SWLing Post report.
- **What has not been tested on a DP-666 yet:** flashing the package, SSB and VHF reception, and whether the settings and memory channels of v2.20 survive the switch. The guide says so where it matters.
- **Pages updated, without a full check:** Home, First steps, Brazil, Hardware, Settings, Common problems, Messages and codes, Megatron vs. official, Backup, Comparison, Lab and Glossary. They show both dates.
- **Fixed the same day:** the first version of this update cited Anatel Resolution No. 697/2018 as in force. It was repealed in 2023; the amateur radio bands are now in the PDFF and in Act No. 926/2024, with the same limits.
- **Fixed along the way:** the charge LED when charging ends, which the guide called green on one page and blue on others. The two sources differ, and now the three pages say so.

### Reopened on December 7, 2026

- **DX-286 and indoor interference:** confirmed by user reports. In a comment on the SWLing Post, an owner of three units says that on MW the telescopic antenna picks up a lot of noise from household devices, and that the display itself makes a whine that goes away when it is turned off. The antenna switch had already been confirmed in the Newegg listing.
- **Teardown photos (wijnants.info):** Guido Schotmans, August 4, 2025, updated August 12, 2025; four photos of the opened radio. The encoder error and the fix, a small plastic piece between the encoder solder joints and the contacts behind the display, match what the guide says.
- **Headless TEF Lite:** the FMDX.org launch article (May 21, 2025) expected about €50, plus shipping, varying by seller. The July and August 2025 newsletter confirms sales through DXC.cz, with EU VAT already in the price.

## Source links

On December 6, 2026, the checker opened the 130 links the pages had. Eight were broken:

- **Replaced:** MC Ordinance 290/2010 (now on Anatel's portal), the FMDX.org note on FMSI (now the PE5PVB code) and both NXP pages (TEF668X and PCA9555), which moved.
- **Marked as offline:** the 2024 Ministry of Communications answer and the RDS Forum glossary. The source stays listed, with the notice.
- **No answer in time:** both Analog Devices links (MAX97220). The addresses exist; the site was just slow to answer the checker.

Every week, an automatic check opens the links again and flags any new firmware version.

## History

- **December 25, 2026:** new Antennas page, with nine original illustrations: which one to use on each band, lengths, how to set them up, how to connect to the SMA and safety. In Megatron vs. official, the answer to "Do I need to modify the radio?": no. Loop and dipole joined the Glossary.
- **December 24, 2026:** the guide now covers v3.0 of the official firmware, released the day before: SSB, VHF, spectrum, physical keypad, new shortcuts, menus and settings, with the "New in 3.0" tag. New section on Brazil, with amateur radio, citizens band and aviation. Table of which firmware to choose. Step-by-step for a first SSB session and a list of Brazilian shortwave stations. An index on every reading page and a proper page for addresses that don’t exist. A search that understands everyday questions, "The radio won’t turn on" in Common problems and what to expect when moving from v2.20 to v3.0. The automatic check went from monthly to weekly. 17 new terms in the Glossary, among them SSB, VHF and spectrum.
- **December 7, 2026:** photos of the Megatron Mod17 screen in Using the radio and Megatron vs. official, with the station name and text blurred; open verification points reopened: the DX-286 and indoor interference, the expected price of the Headless TEF Lite and the teardown photos on wijnants.info; link to the Raddy manual in Common problems.
- **December 6, 2026:** the radios side by side in Comparison, with the prices seen in listings that day; videos by other people in Using the radio; CI now fails a pull request with a broken link that has no notice, and runs a smoke test before the rest. Apple's design guidelines revisited: 44 × 44 simulator keys, the top safe area in the interactive guide, text up to 310% without clipping and visual feedback on touch. The "Your radio" filter on Screen messages and codes, Common problems and Radio settings, which shows only what applies to your radio's firmware; "Found a mistake?" at the end of every page; a tested badge on the backup and flashing sections; a print button and the [complete guide as a PDF](guia-completo/). First steps, with a shortcut at the top of the Home page; a glossary of 32 terms, linked from the first time each one appears on the other pages; still images in place of the 3D views when the browser has no WebGL. Pages checked against their sources; this page. Titles, descriptions and search engine data on every page. Site inventory. One top bar, the same on every page.
- **December 4 and 5, 2026:** Apple's design guidelines (touch targets, text, safe area), adjustments for Mac and iPad and the radio's themes in the guide.
- **November 28, 2026:** monthly automatic check of links and firmware versions.
- **November 21, 2026:** screen codes page; installable guide that works offline; reading pages with their own address; automated tests and publishing.
- **November 20, 2026:** virtual radio.
- **November 19, 2026:** light and dark themes and component catalog.
- **November 18, 2026:** hardware checked against the V2.5.3 schematic; menu navigation; menu explorer.
- **November 17, 2026:** radio photos and 3D view.
- **November 16, 2026:** first release, with the CC BY 4.0 license and the English version.
