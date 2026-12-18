# Water/Methanol Injection Controller

**An open-hardware controller for water/methanol injection on 12 V cars, built around a Seeed XIAO ESP32-S3.**

It drives the pump and solenoid valve, reads line pressure, two intake-air temperatures and the tank level,
talks CAN, and is set up from your phone over its own Wi-Fi. All wiring goes through one sealed automotive
connector.

![Rev D board, 3D render](outputs/board-angle.png)

> **Status: Rev D, pre-release.** The design passes KiCad's ERC and DRC and the main circuits have been
> simulated, but the board has not yet been built and tested on a car. Treat it as a design to review,
> not a finished product.

ðŸ“˜ **[Read the manual (PDF, v0.9)](docs/WaterMeth-Controller-Manual-v0.9.pdf)**: build, install, set up
and troubleshoot.

---

## Features

- **Pump driver, 10 A**: low-side MOSFET with a dedicated gate driver, PWM from 100 Hz to 1 kHz, and
  current sensing (INA240) so the firmware can watch the pump current and cut it on a fault
- **Solenoid valve driver, 2 A**: solid-state, with no relay to wear out, and off whenever the controller is
  unpowered, in reset or booting
- **Sensor inputs**: 0.5â€“4.5 V pressure sensor (250 psi), two NTC intake-air-temperature sensors (before
  and after the nozzle) and a tank-level switch
- **CAN bus** (TCAN1042V, CAN FD capable) with ESD protection and a jumper for the 120 Î© terminator
- **Automotive protection**: reverse-battery MOSFET (nothing to blow), 15 A blade fuse, TVS diodes for load
  dump, polyfuses, and a separately protected sensor 5 V rail
- **Setup from your phone**: the board runs its own Wi-Fi access point and web page for live data, tuning
  and logging. No app is needed.
- **One connector**: TE AMPSEAL 14-way, panel-mounted, sealed
- **80 Ã— 73 mm**, two layers, all parts on the top side, 2 oz copper

## The board

| Top | Bottom |
|---|---|
| ![Top](outputs/board-top.png) | ![Bottom](outputs/board-bottom.png) |

## Wiring: connector J1 (TE AMPSEAL 14)

| Pin | Function | Pin | Function |
|---|---|---|---|
| 1 | Sensor +5 V | 8 | Tank level switch |
| 2 | Pump âˆ’ (switched) | 9 | +12 V battery in |
| 3 | Pump + / solenoid + (fused 12 V out) | 10 | IAT 1 signal |
| 4 | +12 V battery in | 11 | IAT 2 signal |
| 5 | Ground in (battery âˆ’) | 12 | Pressure signal (0.5â€“4.5 V) |
| 6 | CAN H | 13 | Solenoid âˆ’ (switched) |
| 7 | CAN L | 14 | Sensor ground |

The header is 1-776261-1. The mating plug is 776273-1, and the gold contacts are 770520-3, bought
separately. The pinout is also printed on the back of the board.

![Wiring harness](outputs/harness-diagram.png)

## Getting started

1. **Read the [manual](docs/WaterMeth-Controller-Manual-v0.9.pdf)**, especially the safety chapter and
   the quick start.
2. **Order the board.** The Gerbers are in [`outputs/WaterMethController-gerbers.zip`](outputs/WaterMethController-gerbers.zip)
   and the JLCPCB assembly files are in [`outputs/JLCPCB/`](outputs/JLCPCB/). Order **2 oz copper**,
   because the 10 A pump rating assumes it.
3. **Order the parts.** There are ready-to-upload BOMs for [Mouser](outputs/WaterMethController-Mouser-BOM.csv)
   and [LCSC](outputs/WaterMethController-LCSC-BOM.csv), each sized for 2 boards. Alternates are listed in
   [`outputs/alternates.md`](outputs/alternates.md). The harness plug and contacts are not in the BOMs.
4. **Build and bring it up** using the [assembly guide](outputs/assembly-guide.md) and the
   [bring-up checklist](outputs/bringup-checklist.md). Test reverse polarity first.
5. **Flash the firmware.** It lives in its own repo,
   **[DIYWaterMethInjection](https://github.com/averyizatt/DIYWaterMethInjection)**. A pin-test sketch is in
   [`firmware/bringup/`](firmware/bringup/).

A rough cost for 5 bare boards plus the parts and harness connector for one board is **about $105â€“135**
(see [`outputs/BOM-cost-estimate.md`](outputs/BOM-cost-estimate.md)).

## Repository layout

| Path | What's there |
|---|---|
| `WaterMethController.kicad_pro` | KiCad 10 project: the schematic (6 sheets) and the PCB |
| `WaterMeth.pretty/`, `3dmodels/` | Project footprints and STEP models (XIAO ESP32-S3, TE AMPSEAL header) |
| `docs/` | The [manual](docs/WaterMeth-Controller-Manual-v0.9.pdf) and the full [design notes](docs/design-notes.md) |
| `outputs/` | Schematic PDF, Gerbers, BOMs, assembly drawing, 3D STEP of the board, renders, enclosure (OpenSCAD) and check reports |
| `sim/` | LTspice netlists and results for the pump, solenoid, reverse battery, sensor inputs and load dump |
| `scripts/` | Python generator for the design, built on the shared pcbkit toolkit (a separate repo, not yet public) |
| `firmware/` | Generated `pins.h` and a bring-up sketch |
| `datasheets/` | Datasheets for the main parts |

## Design notes

Everything behind the design is in **[docs/design-notes.md](docs/design-notes.md)**: datasheet checks, part
substitutions, the LTspice simulation results with hand calculations, the ratings and thermal checks, and
how to regenerate the board from the scripts.

A few headline results:

- Pump PWM should stay between **100 Hz and 1 kHz**. Above that, the bulk capacitors run past their
  ripple rating, and 2â€“10 kHz sits on the harness resonance.
- At 85 Â°C ambient and 10 A, the hottest parts (the reverse-battery MOSFET and the freewheel diode) stay
  within their ratings.
- The board survives a load dump from a modern, internally clamped alternator. It is **not** protected
  against an unclamped load dump.

## Safety

Water/methanol injection can damage an engine if it fails, for example by injecting too much or by
failing to inject when the tune expects it. Methanol is toxic and flammable. This is an unproven, hobby
design provided as-is, with no warranty. Read the safety chapter of the manual before installing it,
and make sure your tune has a failsafe.

---

Designed by Avery Izatt Â· [averyizatt.com](https://averyizatt.com)
