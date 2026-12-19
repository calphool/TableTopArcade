# TableTopArcade

A 3D-printable tabletop arcade toy: the **Recliner 7-inch**, a small two-player
cabinet built around a Raspberry Pi 5 and a 7-inch LCD.

![Rendered design view](DesignView.png)

## At a glance

| | |
|---|---|
| Screen | 7-inch LCD, mounted reclined behind a bezel (touch layer left unplugged) |
| Controls | 1 joystick, 4 large buttons (A–D), small Coin / Start / P1 / P2 switches |
| Compute | Raspberry Pi 5 with active cooler, NVMe board |
| Power | Geekworm X1203 power board, 10,000 mAh-class battery pack |
| Input controller | Raspberry Pi Pico |
| Audio | Speaker, sound exits through the base |
| Overall size | 6.9 × 8.2 × 8.7 in |

## Repository contents

| File | Description |
|---|---|
| `ReclinerArcade.FCStd` | FreeCAD model (saved with FreeCAD 1.1) of the cabinet and component mockups |
| `DesignView.png` | Rendered view of the finished cabinet |
| `SideView.png` | "7-Inch Fit Check": to-scale side view of the internal layout |
| `LICENSE` | MIT license |

## The CAD model

`ReclinerArcade.FCStd` is organized into two groups.

**Printed_Parts**: the parts to 3D print:

- `Base`, `Deck`, `Side_Left`, `Side_Right`, `Bezel`, `Hood`, `Back`, `Tray`
- `Port_Plate`
- `Joystick_Bracket`, `Bracket_CoinStart`, `Bracket_P1`, `Bracket_P2`
- `Ball_Top` (joystick knob)

**Mockups_Do_Not_Print**: stand-ins for purchased components, used only to
check fit:

- `Screen`, `HDMI_Plug`
- `Raspberry_Pi_5`, `NVMe_Board`, `X1203`, `Battery`, `Pico`, `Speaker`
- `Joystick`, `Big_Button_A`–`D`
- `Small_Switch_Coin`, `Small_Switch_Start`, `Small_Switch_P1`, `Small_Switch_P2`

The parts are stored as plain solids (`Part::Feature`) with no parametric
history, so dimension changes mean reworking the geometry directly.

## Internal layout

![Side view fit check](SideView.png)

Key layout decisions, from the fit check (part thicknesses are estimates):

- The electronics stack sits at the back of the base: battery pack on the
  bottom, then the X1203 power board, the Pi 5 with its active cooler, and the
  NVMe board above the cooler.
- Warm air exits through vents in the back panel.
- The speaker sits in the base between the electronics stack and the screen.
- The screen connects with a right-angle HDMI cable to clear the base.
- The joystick and buttons need about 1 in of clearance below the deck.

## Status

Early design stage. The cabinet and fit check are modeled; not yet in the repo:

- STL/3MF exports and print settings
- Bill of materials with specific part sources
- Wiring and assembly instructions
- Pico input firmware and Raspberry Pi software setup

## License

MIT; see [LICENSE](LICENSE).
