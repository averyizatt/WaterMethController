# Thermal estimate - WaterMethController

Ambient 85 C. 1 part(s) over their limit. Estimates only: RthJA depends on the copper around each part.

| Ref | Part | Heat | Thermal path | Result | | Source |
|---|---|---|---|---|---|---|
| D6 | 15V | 0.146 W | RthJA 338 K/W | Tj 134 C (max 150) | WARM | sim gate_supply P_Z |
| D7 | STPS1045B | 0.866 W | RthJA 50 K/W | Tj 128 C (max 150) | WARM | sim pump P_DFW |
| Q1 | IPD025N06N | 0.263 W | RthJA 40 K/W | Tj 96 C (max 175) | OK | sim pump P_Q |
| Q2 | IPD025N06N | 0.010 W | RthJA 40 K/W | Tj 85 C (max 175) | OK | sim solenoid P_Q_on |
| Q3 | IPD50P04P4L-11 | 0.987 W | RthJA 62 K/W | Tj 146 C (max 175) | OK | sim pump P_QREV |
| R16 | 680R | 0.109 W | rated 0.12 W, 0.10 W at 85 C | 106 % of derated rating | **TOO HOT** | sim gate_supply P_RZ |
| R22 | 5mR 3W | 0.493 W | rated 3.00 W, 2.47 W at 85 C | 20 % of derated rating | OK | sim pump P_SHUNT |
| U1 | AP63205WU | 0.350 W | RthJA 89 K/W | Tj 116 C (max 160) | OK | electrical.POWER |
