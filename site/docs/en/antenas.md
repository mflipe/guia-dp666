# Antennas

The DP-666 has no internal antenna: everything comes in through the SMA connector on top. The telescopic antenna in the box handles FM well and is a good start for the rest. Here is which antenna to use for each thing you want to hear, how to set it up and how to connect it without damaging the radio.

!!! note "Where this advice comes from"
    Few antenna tests with the DP-666 have been published. The main one is from the SWLing Post, March 2026. The loop and mini-whip comparisons were made with other receivers, and the telescopic and dipole lengths are calculated. Nobody here has tested every antenna on the radio.

## Which antenna for each use

<!--ANTENA:mapa-->

No antenna is good at everything. People who listen to a bit of everything usually have two: the telescopic and a wire or a loop.

- **FM only:** the telescopic antenna in the box is enough.
- **First improvement:** a few meters of wire. It costs little and changes shortwave.
- **Medium wave:** a loop, because what gets in the way there is noise from the house, and a loop can be turned.
- **Aviation and VHF:** the telescopic at the right length, upright, near a window.

| What you want to hear | Start with | To go further |
| --- | --- | --- |
| FM stations | [telescopic](#antenas--telescopic) fully extended | [dipole](#antenas--fm-dipole) near the window |
| Distant FM (DX) | [dipole](#antenas--fm-dipole) lying flat, so you can turn it | [Yagi](#antenas--fm-yagi) pointed at the station |
| Extended FM, 76 to 87 MHz | [telescopic](#antenas--telescopic) fully extended | dipole cut for 82 MHz, 87 cm on each side |
| Shortwave, at home | [5 to 14 m of wire](#antenas--plain-wire) up high in the room | [active loop](#antenas--active-loop) outside |
| Amateur radio in SSB (v3.0) | the same wire | active loop for 20 meters and up; [mini-whip](#antenas--mini-whip) for 40 and 80 meters |
| Medium wave and longwave | [passive loop](#antenas--passive-loop), connected by cable | mini-whip up high, far from the house |
| Aviation (v3.0) | telescopic upright, at 60 cm, near the window | the same antenna somewhere higher |
| Amateur radio on VHF (v3.0) | telescopic upright, at 51 cm | the same antenna somewhere higher |
| A bit of everything, traveling | telescopic and 7 m of wire with an alligator clip | passive loop, which comes apart |

## Telescopic

<!--ANTENA:medidas-->

The one that comes with the radio is 75 cm long (29½ inches), a quarter wave at 100 MHz. That is why it is good for FM from the start.

- **Right length:** in meters, it is 75 divided by the frequency in MHz. At 125 MHz, for aviation, that gives 60 cm: push the tip in until it matches.
- **Position:** upright for aviation and amateur radio on VHF. On FM, try upright and flat, and keep the better one.
- **VHF needs a clear view:** the waves travel almost in a straight line. A window or a higher floor does more than an expensive antenna.
- **On shortwave and medium wave:** it is too short to give its best, but it brings in the strong stations. Extend it fully and, if you can, clip a wire to it.
- **Mind the connector:** extended, it acts as a lever on the SMA. If the signal suddenly disappears, the internal cable may have come loose (see [Common problems](problemas.md)).

## Plain wire

<!--ANTENA:fio-->

The cheapest improvement for shortwave: 5 to 14 m of thin insulated wire and an alligator clip.

- **What to expect:** in a room full of devices, 14 m of wire around the windows and bookcases let a Qodosen DX-286, which uses the same chip as the DP-666, find 20 shortwave stations. With the telescopic antenna, it found 8. On the DP-666, the same author uses a 15 m wire loop indoors.
- **How to set it up:** strip the end, clip it to the telescopic antenna and run the rest up high in the room, past a window. No exact length is needed.
- **If it gets worse:** too much wire can overload the radio, especially near strong medium wave stations. The sign is hearing medium wave in the middle of shortwave. Shorten the wire.
- **Not for FM or VHF:** on those bands, take the wire off.

## FM dipole

<!--ANTENA:dipolo-->

Two rods or wires in line, with the cable leaving the middle. Each side is 71.5 divided by the frequency in MHz: 73 cm for 98 MHz, the center of the band.

- **Flat, it is directional:** it picks up most from the front and back and almost nothing from the tips. Point a tip at the station that gets in the way and it weakens.
- **Upright, it picks up from all sides:** good if you don’t want to turn anything. The signal changes too, because each station transmits horizontally, vertically or both ways. Keep the position that works better.
- **How to connect it:** coaxial cable, with the center wire on one side and the braid on the other.
- **Ready to buy:** the T-shaped ribbon FM antennas sold for stereos are dipoles. They need an adapter to SMA.

## FM Yagi

<!--ANTENA:yagi-->

The antenna for people who chase distant stations. The extra rods focus reception forward and weaken what comes from behind.

- **How much it gains:** a 3-element Yagi gives at most about 6 dB more than a dipole. A 5-element one, some 8 to 9 dB.
- **Where:** up high and outdoors, with a way to turn it. Read the part on [safety](#antenas--safety) first.
- **When it isn’t worth it:** if you only listen to the stations in your city, you won’t miss it.

## Passive loop

<!--ANTENA:loop_passivo-->

A loop connected by cable, with no battery or amplifier. It is small, works indoors and picks up less electrical noise, which is what hurts medium wave the most.

- **On the DP-666:** a listener in upstate New York uses a YouLoop and picks up, on medium wave, Mexican stations more than 3,200 km away. The author of the SWLing Post test prefers the Terk AM Advantage, a loop with a tuning wheel, also connected by cable.
- **The caveat:** the YouLoop’s maker warns that most radios from other brands are not sensitive enough for it. The signal arrives weaker. Compare how clear it sounds, not the S-meter.
- **Turn the loop:** facing the noise source almost cancels it.
- **Also on FM and VHF:** the YouLoop works up to 300 MHz, as a folded dipole.
- **It needs a cable:** loops that only sit next to the radio pass the signal to its internal ferrite bar, which the DP-666 doesn’t have.

## Active loop

<!--ANTENA:loop_ativo-->

A loop with an amplifier, such as the MLA-30+. It is the choice for shortwave when you can put something outside, on a balcony or window.

- **Where it shines:** above 10 MHz. In a field test, it brought strong signals and little noise on the 25, 19, 16 and 13 meter bands.
- **Where it disappoints:** on medium wave, it only heard the strongest local stations; on 49 and 60 meters, it was well behind the mini-whip.
- **Bigger loop:** it improves the lower bands, but can overload near strong stations. In a test near Chicago, 25 m of wire was too much and 12 m solved it.
- **Check the injector:** the antenna output carries power. Only the receiver output goes to the radio.

## Mini-whip

<!--ANTENA:miniwhip-->

An active antenna a few centimeters long, such as the PA0RDT. In the same field test, it was the best on medium wave and on the lowest shortwave bands, 60 and 49 meters.

- **Where it disappoints:** above about 10 MHz, it brings weak signals and noise.
- **Place:** up high, outdoors and far from the house. Near your devices, it amplifies their noise too.
- **Power:** a battery or supply, with an injector, as on the active loop.

## How to connect to the SMA

<!--ANTENA:conexoes-->

- **Finger-tight only.** Pliers can damage the thread and the internal cable.
- **Heavy cable:** use a short, thin pigtail between the cable and the radio, so the weight isn’t on the connector.
- **RP-SMA:** it is the connector on Wi-Fi antennas. The thread is the same, but the pin is missing, and the radio is left without an antenna.

| The antenna or cable ends in | What to use |
| --- | --- |
| SMA male, with a pin | nothing: screw it straight on |
| BNC male | SMA male to BNC female adapter |
| F male, from a TV antenna | SMA male to F female adapter |
| bare wire | alligator clip on the telescopic antenna |

## Less noise, for free

- **Walk around with the radio:** it runs on a battery. Unplug the charger and look for the quietest corner of the house.
- **Turn off the suspects:** chargers, LED lamps and adapters that carry internet over the power lines.
- **Signal too strong:** on Megatron, use the AM ATT attenuator. On the official firmware, with an active antenna, enter its gain in AM Antenna gain. Both are in [Radio settings](#ajustes).

## Safety

!!! danger "Antenna outside: power lines and lightning kill"
    - **Far from the street’s power lines:** at least 3 meters, and in a place where it can’t reach them even if it falls. If it touches them, don’t touch anything and call the power company.
    - **Don’t install it in rain, wind or lightning,** and don’t use the electricity meter’s pole as a support.
    - **Before a storm, disconnect the outdoor antenna from the radio.** If there is already thunder, don’t touch the cable.
    - **The radio has no lightning protection.** The diode at the input only handles static electricity.

A long outdoor wire also builds up static electricity. Before connecting it, touch the end for a moment to a large or grounded metal object.

## Sources

Photos of each antenna are on the pages below.

- [SWLing Post — The Deepelec DP-666, with the antennas used on it (March 2026)](https://swling.com/blog/2026/03/the-deepelec-dp-666-a-very-interesting-radio/)
- [SWLing Post — the difference a 14 m indoor wire makes, with the DX-286 (October 2025)](https://swling.com/blog/2025/10/a-huge-difference/)
- [SWLing Post — Don Moore compares the PA0RDT mini-whip and the MLA-30+, part 1](https://swling.com/blog/2025/12/portable-antennas-for-serious-dxing-dons-field-tests-from-parks-to-the-open-road-part-1/)
- [SWLing Post — Don Moore, part 2: loop size and overload](https://swling.com/blog/2025/12/don-pushes-portable-antennas-further-loop-size-performance-and-real-world-limits-part-2/)
- [Airspy — YouLoop](https://airspy.com/youloop)
- [OneSDR — FM antenna length](https://www.onesdr.com/fm-antenna-length-calculator/)
- [OneSDR — dipole length](https://www.onesdr.com/dipole-antenna-length-calculator/)
- [L. B. Cebik, W4RNL — FM antennas: dipole and Yagi, with patterns](https://antenna2.github.io/cebik/content/vhf/fm1.html)
- [NeoTeo — FM dipoles, vertical and horizontal](https://www.neoteo.com/en/fm-dipole-antennas-88-108-mhz)
- [Silicon Chip — 5-element FM Yagi (1998)](https://siliconchip.com.au/Issue/1998/March/Build+A+5-Element+FM+Antenna)
- [WiMo — VHF antennas: range and polarization](https://www.wimo.com/en/antennas/vhf-uhf-shf-antennas?p=7)
- [RadioReference — safe wire length for a portable radio](https://forums.radioreference.com/threads/diy-safe-antenna-wire-length-for-clip-on-to-portable-sw-receiver-c-crane-cc-skywave.437578/)
- [Cipher Machines and Cryptology — shortwave listening and static on the wire](https://www.ciphermachinesandcryptology.com/en/swl.htm)
- [Oscar Liang — SMA and RP-SMA](https://oscarliang.com/fpv-antenna-connectors/)
- [Agência Minas — Cemig: safety when installing an outdoor antenna (in Portuguese)](https://www.agenciaminas.mg.gov.br/noticia/cemig-da-dicas-de-seguranca-para-quem-vai-instalar-antena-externa-2015)
- [Canal Rural — why to disconnect the antenna before a storm (in Portuguese)](https://www.canalrural.com.br/alem-do-agro/?p=5203)
- [DEEPELEC — V2.5.3 schematic (copy on device.report)](https://device.report/m/c8b05dfa698c6509bcbf880e0996877211eb1dd541aa5d5131874db1b65809c9)
