# TableTopArcade

A 3D-printable tabletop arcade toy: the **Recliner 7-inch**, a small,
screw-together two-player cabinet built around a Raspberry Pi 5 and a 7-inch
LCD, decorated with the **Retrocade** sticker set.

![Retrocade concept view](ConceptView.jpg)

## At a glance

| | |
|---|---|
| Screen | [Waveshare 7inch HDMI LCD (H)](https://www.waveshare.com/product/raspberry-pi/7inch-hdmi-lcd-h.htm), the plain version, not "with case"; tilted back 33°, HDMI socket pointing down (touch left unplugged) |
| Controls | Adafruit 512 joystick breakout, 4 large panel buttons (A–D), small Coin / Start / P1 / P2 panel switches |
| Compute | Raspberry Pi 5 with Active Cooler, Geekworm X1001 with NVMe SSD |
| Power | Geekworm X1203 UPS board, 12 V DC supply, Geekworm X12-A1 holder with four 18650 cells in parallel (about 13,400 mAh; see [Battery](#battery)) |
| Input controller | Raspberry Pi Pico |
| Audio | HDMI audio to the screen's built-in amplifier, which drives a speaker in the base; sound out through floor and side slots (see [Audio](#audio)) |
| Overall size | 6.9 × 8.2 × 8.7 in |

## Repository contents

| File | Description |
|---|---|
| `ReclinerArcade.FCMacro` | FreeCAD macro that builds the whole design and exports print-ready STLs. **This is the source of truth.** |
| `ReclinerArcade.FCStd` | FreeCAD model produced by the macro, saved with FreeCAD 1.1 |
| `ConceptView.jpg` | Concept view of the finished cabinet with Retrocade artwork |
| `Retrocade stickers.pdf` | Printable sticker set for the sides, bezel, control deck and marquee |
| `SideView.png` | "7-Inch Fit Check": to-scale side view of the internal layout |
| `retrocade_pico_wiring.png` | Wiring diagram for the joystick and buttons to the Pico |
| `tools/sideview.py` | Redraws `SideView.png` from the macro: `freecadcmd -c "exec(open('tools/sideview.py').read())"` |
| `LICENSE` | MIT license |

## Building the model

1. Open FreeCAD (1.1) and run `ReclinerArcade.FCMacro` from **Macro > Macros...**
2. The macro creates a new document with two groups:
   - **Printed_Parts**: one object per part to print
   - **Mockups_Do_Not_Print**: stand-ins for the purchased parts, for checking fit
3. With `EXPORT_STL = True` (the default), it also writes one STL per printed
   part to `~/ReclinerArcade`, already turned the right way up for printing,
   and lists each file's size in the FreeCAD report view.

All sizes are in millimeters. The shapes in the saved `.FCStd` are plain solids
with no parametric history, so make design changes in the macro and run it
again rather than editing the `.FCStd`.

### Settings to check before printing

The top of the macro holds the settings. Some are marked `** MEASURE **`
because they're estimates; measure your own parts and update them:

- `SCR_SHIFT_X`, `SCR_SHIFT_S`: where the picture sits on the screen board
- `SCR_STAND`: front of the screen glass to the front of its circuit board
- `JOY_H`: underside of the deck to the top of the joystick board
- `JOY_SHAFT`: the joystick shaft the ball top presses onto
- `SM_CAP_TOP`: small switch height, collar to top of cap
- `X12_H`: X12-A1 height with cells fitted, underside of the board to the top of the cell holders; the tray height `TZ` follows it

Others are tuned for fit on the printer used so far: `INSERT_HOLE` (4.4),
`BTN_CLEAR` (1.4), `SM_CLEAR` (1.6) and `GAP` (0.3).

## Electronics parts list

| Part | Where to get it | Notes |
|---|---|---|
| Screen | [Waveshare 7inch HDMI LCD (H)](https://www.waveshare.com/product/raspberry-pi/7inch-hdmi-lcd-h.htm) ([Amazon](https://www.amazon.com/dp/B07P8P3X6M)) | Plain version, not "with case": the bezel holds the bare board by its four mounting holes |
| Raspberry Pi 5 | [raspberrypi.com](https://www.raspberrypi.com/products/raspberry-pi-5/) | 4 GB is plenty for retro emulation; 8 GB for headroom |
| Cooler | [Raspberry Pi Active Cooler](https://www.raspberrypi.com/products/active-cooler/) | Official cooler; don't remove it once fitted |
| NVMe adapter | [Geekworm X1001](https://wiki.geekworm.com/X1001) ([Amazon](https://www.amazon.com/dp/B0CPPGGDQT)) | Mounts **on top** of the Pi on 17 mm spacers, over the Active Cooler; Geekworm lists it as compatible with the X1203. Connects by a 30 mm PCIe ribbon and draws up to 5 W through it; an XH2.54 socket takes extra 5 V if the SSD needs more |
| NVMe SSD | Samsung PM9C1b, 256 GB, M.2 2230 or 2242 | Bought separately. The X1001 takes NVMe M-key drives from 2230 to 2280; 2230 or 2242 keeps the drive well inside the Pi's footprint. Some SSDs have trouble with the Pi 5, including the Patriot P300, Kingston NV3 and several WD models; check the list on [Geekworm's X1001 page](https://wiki.geekworm.com/X1001) before buying a different one |
| UPS / power board | [Geekworm X1203](https://geekworm.com/products/X1203), also sold as [SupTronics X1203](https://thepihut.com/collections/raspberry-pi-power-management-hats/products/suptronics-x1203-ups-add-on-for-raspberry-pi-5) | 85 × 68 mm, mounts **under** the Pi and powers it through spring contacts; 5.1 V, up to 5 A out ([wiki](https://wiki.geekworm.com/X1203)) |
| Power supply | [Geekworm PSU60](https://geekworm.com/products/psu60), 12 V 5 A, 5.5 × 2.1 mm plug | Plugs into the X1203's DC jack (6–18 V; Geekworm recommends at least 12 V 3 A). The alternative is a 5 V ≥ 5 A USB-C supply into the X1203's own USB-C socket. **Never power the Pi through its own USB-C port** while the X1203 is fitted |
| Battery cells | Panasonic NCR18650B, unprotected, flat-top, e.g. [Battery Bro](https://batterybro.com/products/panasonic-b-ncr18650b-3400mah-4-8a) or [18650 Battery Store](https://www.18650batterystore.com/collections/18650-batteries/products/panasonic-ncr18650b) | Four cells in parallel ≈ 13,400 mAh. Buy from a dedicated battery shop; fake 18650s are common on general marketplaces |
| Battery holder | [Geekworm X12-A1](https://geekworm.com/products/x12-a1) ([wiki](https://wiki.geekworm.com/X12-A1)) | Geekworm's holder for the X1203: four cells in parallel on a 93.9 × 77.1 mm board. Four parallel XH2.54 sockets connect it to the X1203 and to more X12-A1 boards for extra capacity (stacking needs Geekworm's X12-A1 stacking kit). Comes with XH2.54 cables and M2.5 hardware. Screws to four posts on the floor of the base |
| Speaker | Small enclosed cone speaker, 8 Ω, about 2–5 W, up to 100 × 16 × 40 mm | Plugs into the screen's speaker header; no separate amplifier. Stands upright in front of the battery; the space can't be any deeper or taller without hitting the screen and HDMI plug |

### Battery

The battery is a Geekworm X12-A1: four 18650 cells in parallel on one board,
which lies on the floor of the base under the electronics tray.

The board (93.9 × 77.1 mm) lies with its long side across the case and the
cells running front to back, starting just in front of the port plate
bosses. Its four XH2.54 sockets face the left side. Four M2.5 screws from
Geekworm's kit hold it to 3 mm posts on the floor, which clear the solder
pins underneath. The speaker sits just in front of it.

Geekworm doesn't publish the height with cells fitted. The macro assumes
23 mm (`X12_H`) and puts the tray's underside 2 mm above that, at 31 mm
(`TZ`). Measure yours and update `X12_H`; the tray follows.

More X12-A1 boards can be connected in parallel through their XH2.54
sockets, but a second one won't fit in the base.

Geekworm's rules for the X1203:

- Cells connect **in parallel only**; series wiring burns out the board.
- **Don't use cells with a built-in protection circuit.**
- Cells plug into the board's XH2.54 battery connectors.

That rules out slim LiPo pouches: nearly all have a protection board, and a
pouch without one is a fire risk.

### Audio

The Pi 5 has no analog audio output. It sends sound over the HDMI cable, and
the screen plays it. According to Waveshare's
[manual](https://files.waveshare.com/upload/5/58/7inch_HDMI_LCD_%28H%29_User_Manual.pdf)
and product page, the plain 7inch HDMI LCD (H) has:

- a 4-pin speaker header on the back of the board (the "with case" version
  doesn't list it);
- a built-in amplifier, rated at up to 2.6 W per channel;
- a 3.5 mm headphone jack.

Both outputs work only when the screen is fed over HDMI. On the Pi, set the
audio output to HDMI; it's usually the default with no other audio device
attached.

Waveshare's Amazon listing shows the screen with an 8 Ω 5 W speaker (not
included), so an 8 Ω speaker is the safe choice. Waveshare doesn't give the
header's connector type or pinout, and one table on its product page marks
the plain version as having no speaker output, although the Amazon listing
and the manual both list the speaker connector. Check the connector and its pin labels
on the back of the board before buying a speaker. The speaker space in the
base sits just below the back of the screen, so the lead is short. The back
panel is the fallback if a bigger speaker is needed.

## Printed parts

| Part | Notes |
|---|---|
| `Insert_Test` | **Print this first.** Five posts with 4.0–4.8 mm holes (notches count up from 4.0); set `INSERT_HOLE` to the size that holds an insert best |
| `Base` | Holds the battery, speaker, tray and Pico; vents, sound slots and recesses for stick-on feet |
| `Deck` | Control deck with holes for the joystick, buttons and switches |
| `Side_Left`, `Side_Right` | Side panels |
| `Bezel` | Screen frame; the screen mounts to its back |
| `Hood` | Title panel and top |
| `Back` | Back panel with vent slots |
| `Tray` | Electronics tray over the battery, carries the Pi 5 / X1203 stack |
| `Port_Plate` | Blank rear plate: cut your own openings for the ports you use, including the X1203's DC power jack |
| `Joystick_Bracket` | Holds the joystick board under the deck |
| `Bracket_CoinStart`, `Bracket_P1`, `Bracket_P2` | Hold the small switches up under the deck |
| `Ball_Top` | Joystick knob, presses onto the shaft |
| `Joystick_Ring` | Dust ring, like an arcade joystick's: lies on the deck around the ball's stem and slides with the stick to hide the hole |

## Hardware

Every case screw is M3 and threads into an **M3 × D5 × L4 brass heat-set
insert** (39 inserts in total). The M3 screws never cut threads into the
printed plastic.

| Screw | Qty | Used for |
|---|---|---|
| M3 × 10 flat head | 19 | bezel 4, deck 5, hood 4, back 4, port plate 2 |
| M3 × 6 pan head | 6 | small switch brackets (up into the deck) |
| M3 × 8 pan head | 10 | screen 4, tray 4, joystick bracket 2 |
| M3 × 12 pan head | 4 | side panels, from underneath the base |

Also needed: M2.5 spacers and screws for the Pi / X1203 stack, and four
M2 × 5 screws for the Pico. The X12-A1 battery screws down with four
M2.5 × 5 screws from its kit; these and the Pico screws thread straight into
printed posts. The macro assumes about 10 mm between the X1203
and the Pi; check the height of the spacers you use.

Press each insert in from the face the screw comes from, before assembly.

## Assembly order

1. Side panels onto the base
2. Battery, speaker, the tray with the Pi stack, and the Pico
3. Screen onto the bezel, plug in its cables, then the bezel into the case
4. Apply the deck sticker (see [Stickers](#stickers)), then the four big
   buttons (nuts underneath), the small switches in their brackets, and the
   joystick onto the deck; then the deck onto the base. Lay the joystick ring
   over the hole before pressing on the ball top
5. Hood
6. Back panel and port plate

## Stickers

[`Retrocade stickers.pdf`](<Retrocade stickers.pdf>) holds the artwork, for
glossy sticker paper on US Letter: an instruction sheet, then one sheet each for
the left side panel, right side panel, screen bezel, and control deck plus
marquee.

| Sticker | Size | Notes |
|---|---|---|
| Left side panel | 128 × 169 mm | |
| Right side panel | 128 × 169 mm | |
| Screen bezel | 134 × 171 mm | Cut out the screen window too |
| Control deck | 168 × 76 mm | 11 holes and 3 notches along the front edge |
| Marquee | 124 × 29 mm | Goes on the front of the hood |

- Print at 100% / Actual size, not Fit to page, and check the 100 mm ruler on
  the first sheet before cutting.
- Cut on the thin blue line. The art runs 3 mm past it (bleed), so a slightly
  off cut leaves no white edge. A print shop with a plotter can use the blue
  line as the cut path.
- Apply the deck sticker before the buttons, joystick and screws go in. Line it
  up using the holes and press it down from the middle outward.

## Internal layout

![Side view fit check](SideView.png)

The side view is a section through the middle of the case, drawn to scale from
the FreeCAD model. Key layout decisions (part thicknesses are estimates):

- The electronics stack sits at the back of the base: battery pack on the
  bottom, then the X1203 power board, the Pi 5 with its active cooler, and the
  NVMe board above the cooler. The tray sits at 31 mm to clear the X12-A1
  battery.
- Cool air comes in through side slots in the base; warm air exits through
  vents in the back panel.
- The speaker stands in the base just in front of the battery, under the
  bottom of the screen.
- The screen connects with a right-angle HDMI cable to clear the base.
- The joystick and buttons need about 1 in of clearance below the deck.

## Controls wiring

![Pico wiring diagram](retrocade_pico_wiring.png)

The Pico reads the controls and connects to the Pi 5 over its micro-USB port.

| Control | Pico pin |
|---|---|
| Joystick VRx | GP26 (ADC0) |
| Joystick VRy | GP27 (ADC1) |
| Joystick +5V pin | 3V3 |
| Joystick GND | AGND |
| P1 | GP2 |
| Coin | GP3 |
| Start | GP4 |
| A (bottom) | GP16 |
| B (right) | GP17 |
| C (left) | GP18 |
| D (top) | GP19 |
| P2 | GP20 |

- Power the joystick from 3V3, not 5 V. Its outputs then stay within the
  range the Pico's ADC pins accept.
- Each button connects between its GPIO pin and ground. One ground wire runs
  through every button to a Pico GND pin, so the firmware uses the internal
  pull-ups and reads a press as low.

## Status

The case is modeled, with fit-check mockups, STL export, hardware list and
assembly order. Still to do:

- Measure the X12-A1 with cells fitted and update `X12_H`
- Choose a speaker that fits in 100 × 16 × 40 mm
- Find which edge the X1203's DC jack is on, for the port plate opening
- Measure the parts marked `** MEASURE **` and update the macro
- Power wiring diagram (X1203, battery, Pi 5, screen)
- Pico input firmware and Raspberry Pi software setup

## License

MIT; see [LICENSE](LICENSE).
