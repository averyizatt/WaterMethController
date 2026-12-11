# Assembly guide - WaterMethController

Made by pcbkit from the design; re-run `sh scripts/export.sh` after any board change. Keep `outputs/WaterMethController-assembly.html` (interactive BOM) open while you solder: click a line and its pads light up, pin 1 is marked, and the Placed ticks are kept in the browser.

**Check the boards first:** this guide matches the gerbers made 2026-11-20 10:26 (`outputs/WaterMethController-gerbers.zip`). Boards ordered from older gerbers may not match these parts.

## 1. Kitting: check the delivery

Tick each line as you find its bag. Count the tiny parts now - a missing 0805 is easier to reorder today than to discover with the board half built.

| ✓ | Supplier | Order number | Part | Fits | Per board |
|---|---|---|---|---|---|
| [ ] | LCSC | C2071056 | AP63205WU-7 | U1 | 1 |
| [ ] | LCSC | C2653784 | UCC27517ADBVR | U3 U6 | 2 |
| [ ] | LCSC | C2060769 | INA240A1DR | U5 | 1 |
| [ ] | Mouser | 187-CL32B106KBJNNNE | CL32B106KBJNNNE | C1 | 1 |
| [ ] | Mouser | 187-CL21B104KBCNNNC | CL21B104KBCNNNC | C2 C3 C7 C8 C9 C10 C11 C12 C13 C16 C17 C18 C19 | 13 |
| [ ] | Mouser | 187-CL31A226MOHNNNE | CL31A226MOHNNNE | C4 C5 | 2 |
| [ ] | Mouser | 603-CC805KKX5R8BB106 | CC0805KKX5R8BB106 | C6 | 1 |
| [ ] | Mouser | 603-CC805KKX7R9BB105 | CC0805KKX7R9BB105 | C14 C21 | 2 |
| [ ] | Mouser | 667-EEH-ZA1H101P | EEH-ZA1H101P | C15 C24 | 2 |
| [ ] | Mouser | 81-GRT31CR61H106KE1L | GRT31CR61H106KE01L | C22 C23 | 2 |
| [ ] | Mouser | 576-SMBJ24A | SMBJ24A | D1 | 1 |
| [ ] | Mouser | 621-B340A-F | B340A-13-F | D2 | 1 |
| [ ] | Mouser | 863-MBR140SFT1G | MBR140SFT1G | D3 D9 | 2 |
| [ ] | Mouser | 859-LTST-C171KGKT | LTST-C171KGKT | D4 | 1 |
| [ ] | Mouser | 863-NUP2105LT1G | NUP2105LT1G | D5 | 1 |
| [ ] | Mouser | 621-BZT52C15-F | BZT52C15-7-F | D6 | 1 |
| [ ] | Mouser | 511-STPS1045B-TR | STPS1045B-TR | D7 | 1 |
| [ ] | Mouser | 576-SMCJ24A | SMCJ24A | D8 | 1 |
| [ ] | Mouser | 621-B360AM-13-F | B360AM-13-F | D10 | 1 |
| [ ] | Mouser | 863-SZMMSZ5240BT1G | SZMMSZ5240BT1G | D11 | 1 |
| [ ] | Mouser | 576-1812L050/60MR | 1812L050/60MR | F1 | 1 |
| [ ] | Mouser | 652-MF-NSMF020-2 | MF-NSMF020-2 | F2 | 1 |
| [ ] | Mouser | 534-3568 | 3568 | F3 | 1 |
| [ ] | Mouser | 571-1-776261-1 | 1-776261-1 | J1 | 1 |
| [ ] | Mouser | 710-61300211121 | 61300211121 | JP4 | 1 |
| [ ] | Mouser | 710-74438357047 | 74438357047 | L1 | 1 |
| [ ] | Mouser | 726-IPD025N06NATMA1 | IPD025N06NATMA1 | Q1 Q2 | 2 |
| [ ] | Mouser | 726-IPD50P04P4L11AT2 | IPD50P04P4L11ATMA2 | Q3 | 1 |
| [ ] | Mouser | 603-RC0805FR-071KL | RC0805FR-071KL | R1 R23 | 2 |
| [ ] | Mouser | 603-RC1206FR-072K49L | RC1206FR-072K49L | R2 R5 R10 | 3 |
| [ ] | Mouser | 603-RC0805FR-0710KL | RC0805FR-0710KL | R3 R6 R8 R11 R13 R19 R26 R27 | 8 |
| [ ] | Mouser | 603-RC0805FR-0718KL | RC0805FR-0718KL | R4 R7 R9 R12 R14 | 5 |
| [ ] | Mouser | 603-RC0805FR-07120RL | RC0805FR-07120RL | R15 | 1 |
| [ ] | Mouser | 603-RC1206FR-07680RL | RC1206FR-07680RL | R16 | 1 |
| [ ] | Mouser | 603-RC0805FR-074K7L | RC0805FR-074K7L | R17 R24 | 2 |
| [ ] | Mouser | 603-RC0805FR-0710RL | RC0805FR-0710RL | R18 R25 | 2 |
| [ ] | Mouser | 603-RC0805FR-07100KL | RC0805FR-07100KL | R20 | 1 |
| [ ] | Mouser | 603-RC0805FR-0715KL | RC0805FR-0715KL | R21 | 1 |
| [ ] | Mouser | 71-WSLP25125L000FEA | WSLP25125L000FEA | R22 | 1 |
| [ ] | Mouser | 595-TCAN1042VDRQ1 | TCAN1042VDRQ1 | U2 | 1 |
| [ ] | Mouser | 713-113991114 | 113991114 | U4 | 1 |
| [ ] | Mouser | 576-0297015.WXNV | 0297015.WXNV | F3 | 1 |
| [ ] | Mouser | 710-60900213421 | 60900213421 | JP4 | 1 |

## 2. Method

All 76 parts are on the top side; 4 are through-hole (F3, J1, JP4, U4).

Everything can be done with a fine-tip iron (and a hot plate or hot air is quicker). Work through the stages in order.

**Tools:** fine conical or 1 mm chisel tip (and a 2-3 mm chisel for the power parts), 0.5 mm solder, no-clean flux (gel or pen), solder wick, fine tweezers, a magnifier or microscope, isopropyl alcohol and a brush, a multimeter.

## 3. Soldering order

Within a stage, group the same values: one bag open at a time. Each line: ref(s) - value - package - polarity.

### Stage 2: ICs and small transistors

_SOT / SOIC / TSOT packages._

| ✓ | Refs | Value | Package | Orientation |
|---|---|---|---|---|
| [ ] | D5 | NUP2105L | SOT-23 | fits one way round |
| [ ] | U1 | AP63205WU | TSOT-23-6 | pin 1 dot to the silkscreen dot |
| [ ] | U2 | TCAN1042V | SOIC-8_3.9x4.9mm_P1.27mm | pin 1 dot to the silkscreen dot |
| [ ] | U3 U6 | UCC27517A | SOT-23-5 | pin 1 dot to the silkscreen dot |
| [ ] | U5 | INA240A1 | SOIC-8_3.9x4.9mm_P1.27mm | pin 1 dot to the silkscreen dot |

### Stage 3: Small passives, diodes and LEDs

_The bulk of the board._

| ✓ | Refs | Value | Package | Orientation |
|---|---|---|---|---|
| [ ] | C2 C3 C7 | 100nF 50V | C_0805_2012Metric | any |
| [ ] | C4 C5 | 22uF 16V | C_1206_3216Metric | any |
| [ ] | C6 | 10uF 25V | C_0805_2012Metric | any |
| [ ] | C8 C9 C10 C11 C12 C13 C16 C17 C18 C19 | 100nF | C_0805_2012Metric | any |
| [ ] | C14 C21 | 1uF 50V | C_0805_2012Metric | any |
| [ ] | C22 C23 | 10uF 50V | C_1206_3216Metric | any |
| [ ] | D3 D9 | MBR0540 | D_SOD-123 | cathode band to the silkscreen bar |
| [ ] | D4 | GREEN | LED_0805_2012Metric | cathode mark (see its datasheet) to the cathode side on the silkscreen / iBoM |
| [ ] | D6 | 15V | D_SOD-123 | cathode band to the silkscreen bar |
| [ ] | D11 | 10V | D_SOD-123 | cathode band to the silkscreen bar |
| [ ] | F2 | 0.2A | Fuse_1206_3216Metric | any |
| [ ] | R1 R23 | 1k | R_0805_2012Metric | any |
| [ ] | R2 R5 R10 | 2.49k | R_1206_3216Metric | any |
| [ ] | R3 R6 R8 R11 R13 R19 R26 R27 | 10k | R_0805_2012Metric | any |
| [ ] | R4 R7 R9 R12 R14 | 18k | R_0805_2012Metric | any |
| [ ] | R15 | 120R | R_0805_2012Metric | any |
| [ ] | R16 | 680R | R_1206_3216Metric | any |
| [ ] | R17 R24 | 4.7k | R_0805_2012Metric | any |
| [ ] | R18 R25 | 10R | R_0805_2012Metric | any |
| [ ] | R20 | 100k | R_0805_2012Metric | any |
| [ ] | R21 | 15k | R_0805_2012Metric | any |

### Stage 4: Power parts

_Big pads soak heat: turn the iron up, use a wide tip and plenty of flux._

| ✓ | Refs | Value | Package | Orientation |
|---|---|---|---|---|
| [ ] | C1 | 10uF 50V | C_1210_3225Metric | any |
| [ ] | C15 C24 | 100uF 50V | CP_Elec_6.3x5.8 | negative stripe away from the + mark |
| [ ] | D1 | SMBJ24A | D_SMB | cathode band to the silkscreen bar |
| [ ] | D2 | B340A | D_SMA | cathode band to the silkscreen bar |
| [ ] | D7 | STPS1045B | TO-252-2 | cathode band to the silkscreen bar |
| [ ] | D8 | SMCJ24A | D_SMC | cathode band to the silkscreen bar |
| [ ] | D10 | B360A | D_SMA | cathode band to the silkscreen bar |
| [ ] | F1 | 0.5A 60V | Fuse_1812_4532Metric | any |
| [ ] | L1 | 4.7uH | L_Wuerth_MAPI-4030 | any |
| [ ] | Q1 Q2 | IPD025N06N | TO-252-2 | tab on the big pad |
| [ ] | Q3 | IPD50P04P4L-11 | TO-252-2 | tab on the big pad |
| [ ] | R22 | 5mR 3W | R_2512_6332Metric | any |

### Stage 5: Buttons, connectors and through-hole parts

_Last: tallest, and they get in the way of everything else._

| ✓ | Refs | Value | Package | Orientation |
|---|---|---|---|---|
| [ ] | F3 | 15A MINI | Fuseholder_Blade_Mini_Keystone_3568 | any |
| [ ] | J1 | AMPSEAL 14 | TE_AMPSEAL_776261_14P_Vertical | any |
| [ ] | JP4 | CAN TERM | PinHeader_1x02_P2.54mm_Vertical | any |
| [ ] | U4 | XIAO ESP32-S3 | XIAO-ESP32-S3-SMD | pin 1 dot to the silkscreen dot |

## 4. After soldering

- [ ] Clean the flux off with isopropyl alcohol and a brush, especially around the USB, the ESD parts and any high-value resistor dividers (flux residue leaks).
- [ ] Inspect every joint under magnification: bridges on fine-pitch pins, tombstoned passives, dull or balled joints on the big pads.
- [ ] Check each polarised part once more against the interactive BOM.
- [ ] Then go to `outputs/bringup-checklist.md`: resistance checks first, no power until they pass.
