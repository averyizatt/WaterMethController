# WaterMethController - thermal analysis (rev as built, Dec 2026)

This analysis comes from the board heat map in pcbkit (`kit/thermal_map.py`). The model reads `WaterMethController.kicad_pcb`:
80.1 x 73.1 mm, 2 layers of 2 oz copper, 1.6 mm FR-4, 328 vias and plated holes, plus every pour, track and pad.
Each part's heat goes into its own pads, and the model solves how that heat spreads through the copper and leaves both faces by
convection and radiation. The heat per part comes from the LTspice sims, the same numbers `thermal.py` uses.
Ambient is 85 C (engine bay), from `scripts/electrical.py`.

Images: `docs/thermal/*.png`. Raw numbers: `docs/thermal/scenarios.json`. The normal export writes the free-air
case to `outputs/thermal-map.png` and `outputs/thermal-report.md`.

## Summary

- **In free air at 85 C, nothing is over its limit, even at the full 10 A pump current.** The hottest copper
  is 121 C, in the Q3 / D7 / Q1 cluster left of centre. Q3 comes out at 122 C. The datasheet estimate was 146 C, and the pours do
  better than the datasheet's minimum-copper figure, as the design notes expected.
- **Q1 runs about 17 K hotter than its own loss suggests** (113 C against 96 C from its datasheet), because it shares
  copper with Q3 and D7. It is still far under its 175 C limit.
- **A sealed box is the real risk.** If the 28 mm box from `enclosure.scad` is closed tight, the air inside
  rises by roughly 30 K. At the full 10 A pump current, D7, U1 and Q3 then end up 0-25 K from their limits.
  With Q3's on-resistance hot (1.7 W), D7 and U1 go over and Q3 sits 2 K under its limit.
- **At the pump current measured on the bench (about 2 A), there is lots of margin, even in a sealed box.**
  So the outcome depends on the pump's current at working line pressure, which has not been measured yet
  (it is listed in `bench-log.md`).
- **The D6 / R16 flags only apply during a 24 V jump start.** At 13.8 V the 15 V zener does not conduct and
  both parts stay cold. The table shows them with the jump-start losses added on top of a full-current pump, so
  it stacks two worst cases together.

## Scenarios

The pump loads are the sim's worst case: 9.5 A pump at 80 % duty, 13.8 V. Q3 0.99 W, D7 0.87 W, R22 0.49 W,
Q1 0.26 W, U1 0.35 W, D6 0.15 W and R16 0.11 W (D6 and R16 at a jump start), 3.2 W in all. Temperatures are
junction estimates (copper under the pads + P x Rth junction-to-pads). For resistors, the table gives the percentage of the
rating derated at their pad temperature.

| Case | Air | Hottest copper | Q3 (175) | D7 (150) | U1 (160) | Q1 (175) | D6 (150) | R22 | Over limit |
|---|---|---|---|---|---|---|---|---|---|
| A. 10 A, still free air | 85 C | 121 C | 122 C | 120 C | 122 C | 113 C | 131 C | 36 % | none |
| B. 10 A, sealed box | 116 C | 151 C | 152 C | 150 C | 152 C | 144 C | 161 C | 155 %* | D6, R16, R22* |
| C. 10 A continuous, Q3 hot (1.7 W), free air | 85 C | 135 C | 137 C | 124 C | 125 C | 117 C | 133 C | 41 % | none |
| D. As C, sealed box | 123 C | 171 C | 173 C | 160 C | 161 C | 154 C | 170 C | >100 %* | D7, U1, D6, R16, R22* |
| E. 2 A pump (bench), sealed box | 94 C | 110 C | 100 C | 103 C | 118 C | 100 C | 128 C | low | none (D6 WARM) |
| F. 10 A, sealed box, Q3 = IPD85P04P4-07 | 113 C | 144 C | 143 C | 145 C | 148 C | 139 C | 157 C | 101 %* | D6, R16, R22* |
| G. 10 A, board on edge, free air | 85 C | 121 C | 122 C | 120 C | 122 C | 114 C | 131 C | 37 % | none |
| H. 10 A, 1 m/s air over the board, free air | 85 C | 114 C | 115 C | 113 C | 115 C | 107 C | 124 C | 30 % | none |

\* R22 is judged against a generic derating, full rating at 70 C falling to zero at 155 C. Vishay derates the WSLP2512 to zero at 170 C instead
(check against the datasheet copy). On that curve R22 is at about 63 % in case B and 54 % in case F, so not
over, but at about 109 % in case D, so still over there. A per-part derating end point in `facts.json` would
let pcbkit use the right curve.

Free air, full pump current (case A):

![case A](thermal/a_free_air.png)

Sealed box, full pump current with Q3 hot (case D), the worst case:

![case D](thermal/d_q3_hot_box.png)

The other cases are in `docs/thermal/`: `b_sealed_box.png`, `c_q3_hot.png`, `e_bench_2A.png`, `f_box_IPD85.png`,
`g_vertical.png` and `h_airflow.png`.

## What helps, biggest first

1. **Do not seal the box, or give it vents top and bottom.** This removes most of the ~30 K box-air rise and
   matters more than anything on the board itself. If the box must be sealed against spray, use a metal lid, or a
   thermal pad from the Q3 / D7 area to the lid.
2. **Limit the pump current to what the pump really needs.** The losses that matter grow with the square of the current (Q1, Q3,
   R22), plus D7 roughly in proportion. Once the working-pressure current is measured, set the firmware's `pump_amps_max`
   (default 10 A) a little above it. At 2-4 A the board barely warms (case E).
3. **Moving air.** At 1 m/s over the board, everything runs 7 K cooler (case H). Standing the board on edge makes
   no difference to speak of (case G).
4. **Q3 = IPD85P04P4-07** (7.3 mohm, same footprint). It takes 9 K off Q3 and about 7 K off the board in the sealed box (case F),
   but does not change which parts are close to their limits.

## How sure is this

- The solver was checked against the exact solution for a point heat source on a copper sheet, and agrees within 1 %
  (`python pcbkit/kit/thermal_map.py --selftest`). On this board the average rise it gives, 18.1 K in case A,
  matches a hand figure of 17.7 K (3.22 W over 58.5 cm2 x 2 faces at about 31 W/m2K).
- On a real board, expect the rises above ambient to be right to about +-20 %, and the order of the hot spots to be more reliable than that.
  - Pessimistic: heat leaving through the part bodies, the AMPSEAL header, the mounting screws and the wiring is ignored.
  - Optimistic: radiation is assumed to reach surroundings at ambient.
- **The sealed-box air rise is the roughest number here.** It is a box the size of the board and 28 mm tall,
  with about 4.5 W/m2K through its walls. A real box bolted to metal will do better, and one in the sun or next to the
  engine will do worse.
- D6's junction figure depends on an assumed 150 K/W from junction to pads for SOD-123. Its pad temperature
  (109 C in case A) is the solid number.
- This is a steady state, which suits continuous spraying. Short pulses of spraying run cooler than shown.

## To confirm on the bench

1. Pump current at working line pressure through the nozzle (already on the bench-log to-do list). Re-run
   the sims at that current, then export.
2. After 20 minutes of continuous spraying in the final box: thermocouple on Q3's tab and on D7, and one in
   the box air. Compare with the model; if the box air rise is far from about 30 K, adjust the box estimate.
3. If the box will be sealed, add `THERMAL = {"enclosed": True}` to `scripts/electrical.py` so every export
   models it.
