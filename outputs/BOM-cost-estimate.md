# BOM with approximate cost (rev D)

Part numbers match `WaterMethController-Mouser-BOM.csv` and `WaterMethController-DigiKey-BOM.csv` (upload them for live prices).
Prices are **rough single-quantity estimates in USD from typical distributor pricing, not live quotes** -
expect each line to be off by 20-30 %, and check stock before ordering. No price was read live;
these are list-price estimates. Part numbers are the ones in the design; the "not
checked" list in the README applies.

## Parts for one board

| Refs | Qty | Part | Each | Line |
|---|---|---|---|---|
| U4 | 1 | Seeed XIAO ESP32-S3 | 7.50 | 7.50 |
| J1 | 1 | TE 1-776261-1 AMPSEAL 14-way vertical header, gold | 9.00 | 9.00 |
| U5 | 1 | INA240A1DR current-sense amplifier, SOIC-8 | 3.50 | 3.50 |
| Q3 | 1 | IPD50P04P4L11ATMA2 reverse-protection MOSFET, DPAK | 1.60 | 1.60 |
| Q1, Q2 | 2 | IPD025N06N MOSFET, DPAK | 2.00 | 4.00 |
| L1 | 1 | Wurth 74438357047 4.7 uH inductor | 1.30 | 1.30 |
| F3 | 1 | Keystone 3568 holder + 15 A mini blade fuse | 2.30 | 2.30 |
| U3, U6 | 2 | UCC27517ADBVR gate driver | 0.90 | 1.80 |
| U2 | 1 | TCAN1042VDRQ1 CAN transceiver | 1.30 | 1.30 |
| R22 | 1 | 5 mohm 3 W shunt, 2512 | 1.50 | 1.50 |
| D7 | 1 | STPS1045B Schottky, DPAK | 1.10 | 1.10 |
| U1 | 1 | AP63205WU-7 buck regulator | 0.90 | 0.90 |
| C15, C24 | 2 | EEHZA1H101P 100 uF 50 V hybrid polymer capacitor, 6.3 x 5.8 mm | 1.30 | 2.60 |
| C22, C23 | 2 | 10 uF 50 V 1206 ceramic | 0.50 | 1.00 |
| F1 | 1 | 1812L050/60MR polyfuse | 0.80 | 0.80 |
| D8 | 1 | SMCJ24A TVS | 0.60 | 0.60 |
| C1 | 1 | 10 uF 50 V 1210 | 0.60 | 0.60 |
| C4, C5 | 2 | 22 uF 16 V 1206 | 0.50 | 1.00 |
| D5 | 1 | NUP2105LT1G | 0.40 | 0.40 |
| D1, D10, F2 | 3 | SMBJ24A, B360AM-13-F, MF-NSMF020-2 | 0.40 | 1.20 |
| D2 | 1 | B340A-13-F | 0.35 | 0.35 |
| JP4 | 1 | Wurth 2-pin header + 60900213421 shunt | 0.30 | 0.30 |
| C6, C14, C21 | 3 | 10 uF 16 V, 1 uF 50 V x2, 0805 | 0.23 | 0.70 |
| D3, D9, D4, D6, D11 | 5 | MBR140SFT1G x2, LTST-C171KGKT LED, BZT52C15-7-F, SZMMSZ5240BT1G | 0.20 | 1.00 |
| C2, C3, C7-C13, C16-C19 | 13 | 100 nF 0805 | 0.10 | 1.30 |
| R1-R21, R23-R27 (no R22) | 26 | 0805 resistors (1 % where marked) | 0.08 | 2.10 |
| | | **Parts per board** | | **about $50** |

## Wiring side (per harness, not in the order BOMs - buy separately)

| Part | Qty | Each | Line |
|---|---|---|---|
| TE 776273-1 AMPSEAL 14-way plug | 1 | 5.00 | 5.00 |
| TE 770520-3 gold contacts | 14 | 0.60 | 8.40 |
| | | **Harness connector** | **about $13** |

## Bare boards (80 x 73 mm, 2 layers)

Most board houses have a minimum of 5 boards.

| Option | 5 boards, before shipping |
|---|---|
| 1 oz copper (pump under about 8 A) | about $5-10 |
| 2 oz copper (recommended for a 10-15 A pump) | about $25-40 |

Shipping is typically $5-20 depending on speed.

## Minimum spend

| What you build | Approximate total |
|---|---|
| 5 bare boards (2 oz) + parts and harness connector for **one** board | **about $105-135** including shipping |
| The same with 1 oz boards (not recommended: the 10 A rating assumes 2 oz) | about $80-105 |
| Parts and harness connectors for all 5 boards (2 oz) | about $360-410 |

Cheaper swaps if you want them: the tin-plated header and contacts save about $5 per unit (but drop the
per-pin current rating, so only with a low-current pump), and a generic 4.7 uH 3 A inductor in the same
4 x 4 mm size saves about $1.50.
