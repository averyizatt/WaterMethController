# Thermal estimate - WaterMethController

Ambient 85 C. 0 part(s) over their limit. Estimates only: RthJA depends on the copper around each part.

| Ref | Part | Heat | Thermal path | Result | | Board model | Source |
|---|---|---|---|---|---|---|---|
| D6 | 15V | 0.146 W | RthJA 338 K/W | Tj 134 C (max 150) | WARM | Tj 131 C (pads 109 C + 150 K/W) WARM | sim gate_supply P_Z |
| D7 | STPS1045B | 0.866 W | RthJA 50 K/W | Tj 128 C (max 150) | WARM | Tj 120 C (pads 117 C + 3 K/W) | sim pump P_DFW |
| Q1 | IPD025N06N | 0.263 W | RthJA 40 K/W | Tj 96 C (max 175) | OK | Tj 113 C (pads 113 C + 3 K/W) | sim pump P_Q |
| Q2 | IPD025N06N | 0.010 W | RthJA 40 K/W | Tj 85 C (max 175) | OK | Tj 101 C (pads 101 C + 3 K/W) | sim solenoid P_Q_on |
| Q3 | IPD50P04P4L-11 | 0.987 W | RthJA 62 K/W | Tj 146 C (max 175) | OK | Tj 122 C (pads 119 C + 3 K/W) | sim pump P_QREV |
| R16 | 680R | 0.109 W | rated 0.25 W, 0.21 W at 85 C | 53 % of derated rating | OK | pads 109 C: 81 % of the rating derated there WARM | sim gate_supply P_RZ |
| R22 | 5mR 3W | 0.493 W | rated 3.00 W, 2.47 W at 85 C | 20 % of derated rating | OK | pads 116 C: 36 % of the rating derated there | sim pump P_SHUNT |
| U1 | AP63205WU | 0.350 W | RthJA 89 K/W | Tj 116 C (max 160) | OK | Tj 122 C (pads 112 C + 30 K/W) | electrical.POWER |

## Board heat map (thermal_map.py)

![heat map](thermal-map.png)

Model of this board: 80.1 x 73.1 mm, 2 copper layers (70/70 um), 1.60 mm FR-4, 328 vias/plated holes, 0.25 mm grid; horizontal board in still air at 85 C. Heat in 3.22 W, out 3.22 W (balance check). Convection top 7.2 / bottom 3.6 W/m2K + radiation ~10.1 W/m2K.

Hottest copper 121 C at (145.3, 99.3) mm; whole board averages 18.1 K over ambient. 0 part(s) over their limit by this model.

Sealed in the 28 mm-tall ENCLOSURE box, the air inside would run roughly 31 K above the ambient (add THERMAL = {"enclosed": True} to electrical.py to model it).

| Ref | Part | Heat | Copper under it | Board model | Limit | | Datasheet RthJA estimate |
|---|---|---|---|---|---|---|---|
| D6 | 15V | 0.15 W | 109 C | Tj 131 C (+150 K/W to the pads) | 150 C | WARM | Tj 134 C |
| U1 | AP63205WU | 0.35 W | 112 C | Tj 122 C (+30 K/W to the pads) | 160 C | OK | Tj 116 C |
| Q3 | IPD50P04P4L-11 | 0.99 W | 119 C | Tj 122 C (+3 K/W to the pads) | 175 C | OK | Tj 146 C |
| D7 | STPS1045B | 0.87 W | 117 C | Tj 120 C (+3 K/W to the pads) | 150 C | OK | Tj 128 C |
| R22 | 5mR 3W | 0.49 W | 114 C | 36 % of rating derated at the pads | 100 % | OK | (see above) |
| Q1 | IPD025N06N | 0.26 W | 113 C | Tj 113 C (+3 K/W to the pads) | 175 C | OK | Tj 96 C |
| R16 | 680R | 0.11 W | 108 C | 81 % of rating derated at the pads | 100 % | WARM | (see above) |
| Q2 | IPD025N06N | 10 mW | 101 C | Tj 101 C (+3 K/W to the pads) | 175 C | OK | Tj 85 C |

Accuracy: grid model of the copper with flat-plate convection; part bodies, screws and wires carry no heat here (pessimistic), thin tracks and relief spokes are averaged over a cell. Trust the rises to about +-20 %, the ranking of hot spots better than that. Settings: THERMAL in scripts/electrical.py.
