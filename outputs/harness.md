# Harness - WaterMethController

Wire gauges are conservative for a bundled harness in a hot engine bay (automotive thin-wall wire). Twist CAN H and CAN L together, and keep sensor wires away from the pump and valve wires.

## J1 - AMPSEAL 14 (1-776261-1)

| Pin | Net | Function | Current | Wire | Colour |
|---|---|---|---|---|---|
| 1 | +5V_SENS | Sensor +5 V | 0.2 A | 22 AWG (0.35 mm2) | orange |
| 2 | PUMP_N | Pump - (switched) | 10.0 A | 16 AWG (1.3 mm2) | any (label it) |
| 3 | VBAT | Pump + and solenoid + (fused 12 V out) | 12.5 A | 14 AWG (2 mm2) - **thicker than the AMPSEAL 770520 contacts take (16 AWG max)**: use 16 AWG and keep the run short, or share the current over two pins | red |
| 4 | VBAT_IN | +12 V battery in | 6.2 A | 18 AWG (0.8 mm2) | red |
| 5 | GND | Ground in (battery negative) | 12.5 A | 14 AWG (2 mm2) - **thicker than the AMPSEAL 770520 contacts take (16 AWG max)**: use 16 AWG and keep the run short, or share the current over two pins | black |
| 6 | CANH | CAN H | signal | 22 AWG (0.35 mm2) | yellow (twisted with CAN L) |
| 7 | CANL | CAN L | signal | 22 AWG (0.35 mm2) | green (twisted with CAN H) |
| 8 | LEVEL_IN | Tank level switch | signal | 22 AWG (0.35 mm2) | any (label it) |
| 9 | VBAT_IN | +12 V battery in | 6.2 A | 18 AWG (0.8 mm2) | red |
| 10 | IAT1_IN | IAT 1 signal | signal | 22 AWG (0.35 mm2) | any (label it) |
| 11 | IAT2_IN | IAT 2 signal | signal | 22 AWG (0.35 mm2) | any (label it) |
| 12 | PRESS_IN | Pressure signal (0.5-4.5 V) | signal | 22 AWG (0.35 mm2) | any (label it) |
| 13 | SOL_N | Solenoid - (switched) | 2.0 A | 22 AWG (0.35 mm2) | any (label it) |
| 14 | GND | Sensor ground | 0.3 A | 22 AWG (0.35 mm2) | black |

Fuse on the board: F3 15A MINI. Fuse the battery feed to the board at the battery as well (wire protection), rated for the wire.

