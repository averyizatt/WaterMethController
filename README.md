# Water-Methanol Injection Controller (rev D)

averyizatt.com

Seeed XIAO ESP32-S3 controller for a water-methanol injection system: PWM pump driver with current sense,
2 A solenoid valve driver, two IAT inputs, 250 psi pressure sensor input, tank level switch, 12 V monitor and
CAN. 80 x 73 mm, two layers, all parts on the top side, one sealed automotive connector for all wiring.

Open `WaterMethController.kicad_pro` in KiCad 10.

## Main connector J1 - TE AMPSEAL 14-way, vertical

Header 1-776261-1 (vertical, gold pins), mating plug 776273-1, contacts 770520-3 (gold) or 770854-3.

**Harness side is bought separately.** The plug 776273-1, CPA clip 2373965-1 and gold sockets 770520-3 are
not in the order BOMs: in November 2026 Mouser had the plug backordered and sold the sockets only in reels of
5000. Buy them loose from a shop that sells AMPSEAL parts individually, or have a harness shop make a
pigtail. Use gold sockets with this gold header.
The header stands up from the board and its 48.8 x 31.4 mm flange screws to the enclosure panel (four
screws, panel cut-out 35.4 x 18.1 mm) - it has no mounting holes in the board. The flange area is kept
clear of parts and overhangs the bottom board edge. Per TE's model the flange underside (and so the inside
of the enclosure panel) is about 14 mm above the board: check the height of the blade fuse in its holder
against that, and use a low-profile mini fuse if needed.
Row 1 = pins 1-5 (the row nearest the centre of the board), row 2 = pins 6-9, row 3 = pins 10-14.
The same list is printed on the back of the board.

| Pin | Function | Pin | Function |
|---|---|---|---|
| 1 | Sensor +5 V | 8 | Tank level switch |
| 2 | Pump - (switched) | 9 | +12 V battery in |
| 3 | Pump + and solenoid + (fused 12 V out) | 10 | IAT 1 signal |
| 4 | +12 V battery in | 11 | IAT 2 signal |
| 5 | Ground in (battery negative) | 12 | Pressure signal (0.5-4.5 V) |
| 6 | CAN H | 13 | Solenoid - (switched) |
| 7 | CAN L | 14 | Sensor ground |

Names used in the schematic: `VBAT_IN` is the battery feed before the fuse (pins 4 and 9), `VBAT` is the same
rail after the fuse (pin 3, pump + and solenoid +), `PUMP_N` is the pump's negative wire (pin 2), which the
MOSFET switches to ground, and `SOL_N` is the solenoid's negative wire (pin 13).

The pump current flows in on pins 4 + 9, out on pin 3, back on pin 2 and returns on pin 5. Pins 2, 3 and 5 are
single pins: use gold contacts and 16 AWG wire there (TE lists the gold contact at 17 A; some listings give
8 A for the tin version). The IAT sensors, pressure sensor and level switch share pin 14 as their ground and
pin 1 as their 5 V - splice in the harness.

## XIAO pin use

| Pin | GPIO | Function | Scaling |
|---|---|---|---|
| D0 | 1 | IAT 1 (ADC) | pin voltage = input x 0.643 |
| D1 | 2 | IAT 2 (ADC) | pin voltage = input x 0.643 |
| D2 | 3 | 12 V supply monitor (ADC) | pin voltage = battery x 0.1304 (3.3 V at 25.3 V) |
| D3 | 4 | Pressure sensor (ADC) | pin voltage = input x 0.643 (0.5-4.5 V -> 0.32-2.89 V) |
| D4 | 5 | Sensor 5 V rail monitor (ADC) | pin voltage = rail x 0.643 - scale the sensor readings by it |
| D5 | 6 | Solenoid valve | HIGH = valve open; 4.7k pull-down keeps it shut otherwise |
| D6 | 43 | Tank level switch (digital) | high = switch open, low = closed to ground. This is the boot-log UART pin: read it only after start-up |
| D7 | 44 | Pump PWM | HIGH = pump on; 4.7k pull-down keeps it off during boot |
| D8 | 7 | Pump current (ADC) | 0.1 V per amp (5 mohm shunt x gain 20) |
| D9 | 8 | CAN TX | |
| D10 | 9 | CAN RX | |

- IAT 1, IAT 2 and tank level have a fixed 2.49k pull-up to the sensor 5 V rail (NTC thermistors, switch to
  ground). The 28k divider sits in parallel with the thermistor - allow for it in the temperature maths.
- The sensor rail is the 5 V rail minus a protection diode, about 4.7 V, and it drifts a little with
  temperature. D4 measures it, so scale the pressure and IAT readings by the measured rail, not by 5.0 V.
- **JP4** (2-pin header): fit the jumper to connect the 120 ohm CAN termination.

## Outputs

- **Pump (rated 10 A)**: IPD025N06N low-side MOSFET driven by a UCC27517A gate driver from the battery rail,
  STPS1045B freewheel diode, 5 mohm shunt + INA240 current sense. Two 10 uF ceramics sit at the freewheel
  diode for the switching edges, with two 100 uF low-ESR hybrid polymer capacitors (C15, C24) behind them.
  **Pump PWM: 100 Hz to 1 kHz** (see Simulation - the bulk capacitors set this limit), soft-start the duty. The pump copper
  is 3-3.5 mm wide and doubled on the bottom layer next to the connector pins: fine for 10 A on 2 oz copper.
- **Solenoid (12 V, 2 A max)**: the same MOSFET + UCC27517A arrangement with a B360A (60 V 3 A Schottky) flyback diode across the
  coil. This is a solid-state switch instead of a mechanical relay: nothing to wear or bounce under
  vibration, and it is off whenever the controller is unpowered, in reset or booting.

## Protection

- **Q3 IPD50P04P4L-11** P-channel MOSFET in the battery feed: a reversed battery is simply blocked, nothing
  is sacrificed. D11 (10 V) limits its gate voltage.
- **F3, 15 A mini blade fuse** (Keystone 3568 holder) after Q3, ahead of everything else. 15 A suits a 10 A
  pump plus the 2 A solenoid.
- **D8 SMCJ24A** on the fused rail: clamps load dump from a modern, suppressed alternator.
- **F1 polyfuse + D2 Schottky + D1 SMBJ24A** ahead of the 5 V regulator.
- **F2 polyfuse + D9 Schottky** on the sensor 5 V rail: a shorted sensor wire does not take down or
  back-feed the logic supply.
- 10k in series with every analog input; TCAN1042V CAN transceiver with NUP2105L ESD diode;
  D3 stops USB back-feeding the car side.

## Datasheet checks (November 2026)

| Part | Source | Result |
|---|---|---|
| AP63205WU (5 V buck) | Diodes DS41326 rev 3-2 | Pinout, 3.8-32 V input (abs max 35 V), EN to VIN allowed, 100 nF BST-SW, L 4.7 uH, CIN 10 uF, COUT 2 x 22 uF confirmed. |
| IPD025N06N (MOSFETs) | Infineon datasheet rev 2.5 + product page | 60 V, 90 A, 2.5 mohm at 10 V gate (3.8 mohm at 6 V), VGS(th) 2.1-3.3 V, needs ~10 V gate drive. Active, not AEC-Q101. |
| UCC27517A (gate drivers, replaced MCP1416) | TI datasheet SLUSBQ0C | Active. 4 A, VDD 4.5-18 V (20 V abs max), UVLO 4.2 V. SOT-23-5 pinout: 1 VDD, 2 GND, 3 IN+, 4 IN-, 5 OUT; IN- tied to GND for non-inverting; VIH 2.4 V max independent of VDD. 1 uF local bypass on each driver (C14, C21). See the gate-driver section under Sourcing review. |
| INA240A1 (SOIC-8) | TI datasheet figure 6-2 | 1 IN-, 2 GND, 3 REF2, 4 NC, 5 OUT, 6 VS, 7 REF1, 8 IN+ - matches the design. |
| TJA1051T/3 | datasheet extracts via search | 1 TXD, 2 GND, 3 VCC, 4 RXD, 5 VIO, 6 CANL, 7 CANH, 8 S; VCC 4.5-5.5 V confirmed. The +/-58 V bus rating was not confirmed. |
| STPS1045B (freewheel) | ST product page / search | 45 V 10 A Schottky, DPAK, active. |
| IPD90P04P4L-04 (reverse protection) | Infineon product page | -40 V, P-channel, 4.3 mohm max, 90 A, DPAK, automotive, active. Gate-source limit not read; clamped to 10 V. |
| AMPSEAL 14-way vertical header | TE customer drawing 776261 rev B (2025) + TE's official STEP model C-0776261-01-3 | Drawing: 14 holes dia 1.75 +/-0.1, 4 mm pitch, rows 4 mm apart, middle row offset 2 mm, no board mounting holes, panel cut-out 35.4 x 18.1. STEP: the same pin positions, flange 48.8 x 32.1, housing on the board 44.4 x 18.1, flange 14 mm above the board. The footprint `WaterMeth:TE_AMPSEAL_776261_14P_Vertical` uses those numbers and TE's STEP as its 3D model. **Pin 1:** TE's drawing and application spec carry no pin-number labels as text, so it was worked out from TE's two official STEP models. Both headers have the same keying rib; in the right-angle model the rib is on the contact row furthest from the board, which is row 1 (lowest pin numbers) in KiCad's AMPSEAL footprint, with pin 1 on the left looking into the mating face with the rib up. So on this board the header goes in **with its keying rib towards row 1 (the row nearest the middle of the board; marked on the silkscreen), and pin 1 is the left-hand pin of that row seen from above.** This rests on KiCad's 23-way footprint numbering being right; the numbers are moulded on the real header and plug, so glance at them before crimping the harness. |
| Keystone 3568 fuse holder | distributor listings | Through-hole, listed at 30 A (some listings 20 A); 15 A fuse fitted. Height above the board not confirmed. |
| EEHZA1H101P (C15, C24) | Panasonic ZA datasheet copy | 100 uF 50 V, **6.3 x 5.8 mm D case** (rev C wrongly had a 10 mm footprint), 2.0 A rms at 100 kHz / 105 C, 28 mohm, frequency correction table above. |
| XAL4030-472ME (L1) | Coilcraft XAL40xx datasheet doc 806, rev 02/25/26 | **Rev C named XAL4020-472ME, which does not exist** (XAL4020 stops at 2.2 uH). XAL4030-472ME: 4.7 uH, DCR 40.1 / 44.1 mohm, current ratings 3.9-5.1 A (well above the regulator's 2 A), 3.1 mm tall, AEC-Q200, same pads as the XAL4020. |
| SMCJ24A (D8) / SMBJ24A (D1) | distributor listings | Both: 24 V standoff, breakdown 26.7-29.5 V at 1 mA, clamp 38.9 V. SMCJ 1500 W / 38.6 A, SMBJ 600 W / 15.5 A. AEC-Q101 versions exist (e.g. Diodes SMCJ24AQ). |
| 1812L050/60MR (F1) | distributor listings | 60 V, 0.5 A hold, 1 A trip, 10 A max fault, 150 mohm, 1812. Rated only to 85 C, so hold current falls under the hood; the logic draws far less than 0.5 A. |
| MF-NSMF020-2 (F2) | distributor listings | 24 V, 0.2 A hold, 0.46 A trip, 1206. Only ever sees 5 V. |
| SS34 (D2) / SS36 (D10) / B5819W (D3, D9) | distributor listings | 40 V / 60 V 3 A SMA (SS36 0.75 V at 3 A); B5819W 40 V 1 A SOD-123, 0.55-0.6 V at 1 A. |
| BZT52C15 (D6) / BZT52C10 (D11) | Diodes / Vishay listings | SOD-123, 370-500 mW depending on maker. Worst case now 0.15 W (R16 680 ohm). |
| WSLP25125L000FEA (R22) | Future Electronics / Vishay WSLP2512 | 5 mohm, **3 W** at 70 C, 1 %, 2512. Do not substitute WSL2512 (no P): that series is 1 W. |
| 10 uF 50 V 1206 X7R (C22, C23) | Murata listings | Parts exist; DC-bias curve not found. Expect about 3-6 uF at 14 V (the simulation assumes 6 uF each). |

Most of these were read from distributor listings or third-party datasheet copies, because the makers'
own sites refused automated fetching; spot-check the actual datasheet of the exact part you buy.

## Sourcing review (November 2026)

The BOM uploaded to Mouser showed three kinds of problem: lines with no real part number (the generic
resistors and capacitors, and MPN fields holding notes such as "MCP1416T-E/OT (NOT the MCP1416R)"), parts
flagged *not recommended for new designs*, and parts on backorder with long lead times. Fixes:

- Every part now has a **Manufacturer** and a clean **MPN** field (`scripts/parts_catalog.py`), carried into
  the schematic, the board and both BOMs.
- Two order files, made for **2 boards**, one line per part number with quantity, refs and a drop-in
  alternate where one exists:
  - `outputs/WaterMethController-Mouser-BOM.csv`: upload at Mouser > BOM Tool. Everything on the board,
    the 15 A fuse (plus one spare) and the jumper shunt. Its first column is Mouser's own catalog number,
    so the tool matches exactly; a bare "3568" matched a Heyco vent plug instead of the Keystone fuse holder.
  - `outputs/WaterMethController-DigiKey-BOM.csv`: upload at DigiKey > BOM Manager. The parts Mouser is
    out of: U1 AP63205WU-7 and U3/U6 UCC27517ADBVR.
  - Which shop gets a part is set by `DIGIKEY` in `scripts/parts_catalog.py`, and Mouser's numbers by
    `MOUSER_PN`. `python scripts/make_order_bom.py 3` makes both for 3 boards.
  - The AMPSEAL harness parts are not included (see the J1 section).

| Ref | Was | Now | Why | Same footprint / pinout? |
|---|---|---|---|---|
| Q3 | IPD90P04P4L-04 | **Infineon IPD50P04P4L11ATMA2** | Mouser design-risk flag; Infineon lists the IPD50P04P4L-11 as active and preferred | Yes: DPAK, G-D(tab)-S |
| U2 | TJA1051T/3 | **TI TCAN1042VDRQ1** | TJA1051T/3 is NRND; TJA1057GT/3J then showed obsolete and MCP2562FD backordered at Mouser (see the third stock pass) | Yes: SO-8, pin 5 VIO, pin 8 STB |
| D5 | PESD2CAN | **onsemi NUP2105LT1G** | PESD2CAN,215 is discontinued; NUP2105L is the common CAN ESD part (pins 1-2 bus, pin 3 GND) | Yes: SOT-23 |
| U5 | INA240A1QDRQ1 | **TI INA240A1DR** | Q1 part backordered with long lead time; same die, commercial grade | Yes: SOIC-8 |
| L1 | Coilcraft XAL4030-472ME | **Wurth 74438357047** (WE-MAPI 4030) | XAL4030 backordered; Wurth part widely stocked: 4.7 uH, 44 mohm, 4.1 x 4.1 x 3.1 mm | New footprint L_Wuerth_MAPI-4030 - same pad positions, pads 0.3 mm longer. Coilcraft XGL4030/XAL4030 still fit |
| D2 | generic SS34 | **Diodes B340A-13-F** | No real part number; B340A is 40 V 3 A SMA, Vf 0.5 V at 3 A | Yes: SMA |
| D10 | generic SS36 | **Diodes B360A-13-F** | 60 V 3 A SMA | Yes: SMA |
| D3, D9 | generic B5819W | **onsemi MBR0540T1G** | Only no-name makers sell B5819W; MBR0540 is 40 V 0.5 A SOD-123, Vf 0.51 V at 0.5 A, IFSM 5.5 A. D3 carries the XIAO (about 0.35 A peak with WiFi), D9 the sensors (0.2 A polyfuse) | Yes: SOD-123 |
| D6, D11 | BZT52C15 / C10 (Taiwan Semi match, flagged) | **Diodes BZT52C15-7-F / BZT52C10-7-F** | Same zeners from a mainstream maker, 500 mW | Yes: SOD-123 |
| R, C | values only | Yageo RC0805FR-07 series (1 %), Samsung, TDK, Murata and Yageo ceramics (see the stock passes below) | Real orderable numbers | Yes |
| D4 | "GREEN" | Lite-On LTST-C171KGKT | | Yes: 0805 |
| JP4 | "2.54 mm header + shunt" | Wurth 61300211121 + 60900213421 shunt | Sullins parts not carried by Mouser | Yes |
| U4 | "Seeed XIAO ESP32-S3" | Seeed 113991114 | Seeed's part number | - |

Unchanged and fine: AP63205WU-7, IPD025N06N, STPS1045B-TR, WSLP25125L000FEA, SMBJ24A, SMCJ24A,
EEH-ZA1H101P, 1812L050/60MR, MF-NSMF020-2, Keystone 3568, TE 1-776261-1 (13-15 week factory lead time,
order it early). Stock changes daily: re-upload the order BOM before buying and use the listed alternates.

**What the swaps change electrically** (re-simulated, `sim/` netlists now use the new models):

- **Q3, the only change with real consequences.** 10.6 mohm max instead of 4.3 mohm. Conduction loss at 10 A
  steady: I^2 x R = 100 x 10.6 mohm = 1.06 W at 25 C, about 1.7 W when hot (on-resistance rises about 60 %
  by 125 C). With roughly 40 C/W from junction to air through the board copper that is a 40-70 C rise -
  fine for the 175 C part even at 85 C under-hood air, but it is now the warmest part at full pump current.
  Simulated (13.8 V, 9.5 A pump at 80 % duty): Q3 dissipates 0.78 W at 1 kHz and 0.99 W at 250 Hz (was
  0.28-0.37 W). Reverse battery: still fully blocked (board rail 0 V at -14 V). Normal polarity: gate
  clamped at -9.9 V, 27 mV drop at 2.7 A. If IPD85P04P4-07 (7.3 mohm, same footprint) is in stock it is
  the lower-loss choice: 0.73 W cold / 1.2 W hot at 10 A.
- **D2 B340A / D10 B360A:** load dump result unchanged (VIN peak 28.7 V, D1 17.5 W / 0.3 J); solenoid
  turn-off now clamps 0.51 V above battery (was 0.45 V), current gone in 9 ms - same behaviour.
- **Bulk capacitors at 1 kHz** with the new parts: 1.41 A equivalent against the 2.0 A rating (71 %).
- **CAN transceiver (now TCAN1042V, see the third stock pass):** 5 V supply, logic from 3.3 V via Vio, same
  pins, supports CAN FD; firmware unchanged. The NUP2105L clamps the bus at about 26-44 V.
- **NUP2105L:** 24 V standoff, 26.2 V breakdown, 350 W - same job as PESD2CAN.
- **INA240A1DR, MBR0540T1G, Wurth inductor, zeners, passives:** same ratings as the parts they replace for
  this circuit; no simulation change.

### Gate drivers changed to UCC27517A, plus second stock pass (November 2026)

The MCP1416T-E/OT went out of stock almost everywhere (Mouser backordered, DigiKey 0, Newark 0), and no other
chip shares its pinout. U3 and U6 are now **TI UCC27517ADBVR** (stocked at DigiKey; Mouser was out when
checked). Same SOT-23-5 footprint, different pins, so the schematic and board were regenerated:

| Pin | MCP1416 (old) | UCC27517A (new) | Wired to |
|---|---|---|---|
| 1 | NC | VDD | VDRV (15 V clamped battery rail, C14 / C21 bypass) |
| 2 | VDD | GND | GND |
| 3 | IN | IN+ | PUMP_PWM / SOL_CTRL (R17 / R24 4.7k pull-downs kept) |
| 4 | GND | IN- (inverting input) | GND, which makes the driver non-inverting |
| 5 | OUT | OUT | R18 / R25 10 ohm gate resistor |

Datasheet checks (TI SLUSBQ0C): VDD 4.5-18 V recommended, 20 V absolute max (D6 clamps VDRV to 15 V). UVLO
starts at 4.2 V, so the MOSFET is never half-driven while the supply comes up. Input high threshold 2.4 V max,
independent of VDD, so 3.3 V logic from the XIAO is fine. A floating IN+ holds OUT low (internal pull-down
plus R17 / R24), so the pump and valve stay off while the controller boots. Peak drive is 4 A, but the 10 ohm
gate resistors limit it to about 1.2 A. Quiescent current is a fraction of a milliamp, well inside the
3 mA VDRV budget used in section 5. The schematic reuses KiCad's onsemi FAN3111C symbol only because its
pinout matches; the **FAN3111C itself is not a substitute** (CMOS inputs that will not see 3.3 V from a 13 V supply).
Alternates: UCC27517ADBVT (250-piece reel) or UCC27517ADBVRG4, same chip.

Re-simulated (`pump_ucc.cir`, `solenoid_ucc.cir`; driver modelled as 5 ohm up / 0.5 ohm down switches from the
datasheet ROH / ROL):

| Pump, 13.8 V, 80 % duty | MCP1416 | UCC27517A |
|---|---|---|
| Q1 loss at 250 / 500 / 1000 Hz | 0.26 / 0.21 / 0.20 W | 0.26 / 0.21 / 0.20 W |
| Turn-off edge (500 Hz-1 kHz) | 24 ns | 17 ns |
| Turn-on edge | 10 ns | 9 ns |
| Drain peak at turn-off (harness ringing) | 32 V | 37.5 V |

The faster turn-off raises the drain spike from the harness inductance by about 5 V. 37.5 V is still well
under Q1's 60 V rating, so R18 stays at 10 ohm; raising it to 22 ohm would slow the edge back down if a real
harness rings harder. The solenoid output is unchanged: 2.0 A on, 0.51 V clamp above battery, current gone
in 9 ms.

Other parts changed after checking Mouser and DigiKey stock (same values, ratings and pads, no simulation
change):

| Ref | Was | Now | Why |
|---|---|---|---|
| C4, C5 | Samsung CL31A226KOHNNNE | Murata GRM31CR61C226ME15L | Samsung backordered (DigiKey: May 2027) |
| C6 | Samsung CL21A106KOQNNNE | Murata GRM21BR61C106KE15L | Samsung backordered |
| C14, C21 | Samsung CL21B105KBFNNNE | Murata GRM21BR71H105KA12L | Samsung backordered |
| JP4 | Sullins PRPC002SAAN-RC | Wurth 61300211121 | Not carried by Mouser |
| D3, D9 | onsemi MBR0540T1G | onsemi MBR140SFT1G (40 V 1 A, SOD-123FL on the SOD-123 pads) | MBR0540 out at DigiKey / Newark |
| D10 | Diodes B360A-13-F | Diodes B360AM-13-F | Current version; Mouser 13,040 in stock |
| D11 | Diodes BZT52C10-7-F | onsemi SZMMSZ5240BT1G (10 V, automotive) | Mouser 43,409 in stock |

### Third stock pass (November 2026)

The Mouser cart showed the replacements above, and a few originals, as backordered or obsolete. Each new
part was checked on findchips for Mouser stock; same value, voltage, size and pads:

| Ref | Was | Now | Mouser stock |
|---|---|---|---|
| U2 | NXP TJA1057GT/3J (obsolete), then Microchip MCP2562FD-E/SN (backordered in the cart) | TI TCAN1042VDRQ1, automotive | 1,157 (findchips) |
| C1 | Murata GRM32ER71H106KA12L (obsolete) | TDK C3225X7R1H106K250AC, 10 uF 50 V X7R 1210 | 2,988 |
| C22, C23 | TDK C3216X7R1H106K160AC (backordered) | Murata GRT31CR61H106KE01L, 10 uF 50 V X5R 1206, AEC-Q200 | 56,817 |
| C4, C5 | Murata GRM31CR61C226ME15L (obsolete) | Samsung CL31A226MOHNNNE, 22 uF 16 V X5R 1206 | 58,795 |
| C6 | Murata GRM21BR61C106KE15L (backordered), then TDK C2012X5R1C106K085AC (not for new designs) | Yageo CC0805KKX5R8BB106, 10 uF **25 V** X5R 0805 (more capacitance left at 5 V) | 142,961 |
| C14, C21 | Murata GRM21BR71H105KA12L (obsolete) | Yageo CC0805KKX7R9BB105, 1 uF 50 V X7R 0805 | 467,307 |
| JP4 shunt | Sullins QPC02SXGN-RC (no match) | Wurth 60900213421 | 266,101 |
| harness | 776273-1, 2373965-1, 770520-3 | removed from the BOM (see the J1 section) | |

- **U2 TCAN1042V:** pinout identical to the TJA1051T/3 (1 TXD, 2 GND, 3 VCC, 4 RXD, 5 VIO, 6 CANL,
  7 CANH, 8 STB), so the board is unchanged. KiCad has no TCAN1042 symbol, so the schematic uses its
  MCP2562-E-SN symbol, which has the same pins. Pin 8 is tied to GND, which is normal (always on) mode.
  Same-pinout alternates: Microchip ATA6563-GAQW1 or MCP2562FD-E/SN, NXP TJA1051T/3/1J.
- **U1 AP63205WU-7** showed backordered at Mouser (the whole AP632xx family, automotive version included),
  so it moved to the DigiKey BOM, where it is in stock; the design is unchanged.
- **Stock numbers:** findchips' Mouser figures can lag the real stock (it showed 3,754 MCP2562FD while
  the cart showed 0), so the Mouser BOM upload is the real check.
- **C22, C23:** no 10 uF 50 V X7R 1206 was in stock, so these are X5R (rated to 85 C, X7R is 125 C). They
  are bulk capacitors on the battery input; the 100 uF polymer capacitors and C1 do most of that job. If
  the board will sit somewhere very hot, swap C22/C23 for an X7R part when one is back in stock.
- Mouser also had UCC27517ADBVR at 0 and INA240A1DR at only 62. The drivers are in the DigiKey BOM.

## Simulation (LTspice, November 2026)

The important circuits were simulated in LTspice 26 in batch mode. The netlists, the raw measurement logs
(`*.txt`) and a results summary are in `sim/`; `sh sim/run_all.sh` re-runs everything.

**Read this first - what the simulations are and are not:**

- LTspice ships no models for these parts, so `sim/models.lib` holds generic models fitted to datasheet
  headline numbers (on-resistance, gate charge, forward voltage, breakdown and clamp voltage). They are
  good for losses, voltages and energy, not for fine switching detail.
- The gate driver is modelled as two switches: MCP1416 7 ohm up / 5 ohm down (original runs), UCC27517A 5 ohm up /
  0.5 ohm down (`pump_ucc.cir`, `solenoid_ucc.cir`). The INA240 is an ideal gain of 20.
- Assumed loads: pump = 1.1 ohm + 500 uH, harness = 40 mohm + 3 uH (about 3 m of wire),
  valve = 6.9 ohm + 30 mH. A real pump will differ; the frequency findings below depend on the harness.
- The AP63205 5 V regulator is not simulated (no model). Heating is not simulated.
- The bulk capacitor's ripple rating and frequency correction factors are from the Panasonic ZA datasheet.

### Changes made because of the simulation

| Part | Was | Now | Why |
|---|---|---|---|
| R16 | 100 ohm | **680 ohm** | A 24 V jump start put 1.2 W into the 0.4 W zener D6 and 0.67 W into R16 (an 0805) |
| D1 | SMBJ22A | **SMBJ24A** | In a load dump the small TVS D1 broke down before the big TVS D8 and took most of the energy |

| C15 | one 100 uF on a 10 mm footprint | **two 100 uF (C15, C24) on the correct 6.3 mm footprint** | One capacitor was overloaded above about 500 Hz PWM, and the footprint did not match the part |
| L1 | XAL4020-472ME | **XAL4030-472ME** | The rev C part number does not exist |

Decided by the simulation: **pump PWM 100 Hz to 1 kHz** (see "bulk capacitor").

### 1. Pump driver (`pump.cir`, `pump_lowf.cir`, `pump_2cap.cir`, rev D: `pump_revd.cir`, `pf_500.cir`, `pf_1k.cir`)

13.8 V battery, 80 % duty. Hand calculation next to the simulated value:

| Quantity | Math | Hand | Simulated |
|---|---|---|---|
| Motor current | D x V / R = 0.8 x 13.8 / 1.1, less harness and diode drops | ~10 A | 9.4-9.6 A |
| Current ripple, 1 kHz | V x D x (1-D) / (L x f) = 13.8 x 0.16 / (500 uH x 1 kHz) | 4.4 A p-p | 4.1 A p-p |
| Current ripple, 20 kHz | same with f = 20 kHz | 0.22 A p-p | 0.22 A p-p |
| Q1 conduction loss | I^2 x Rds x D = 9.5^2 x 2.5 mohm x 0.8 | 0.18 W | 0.20 W (1 kHz) |
| Q1 switching loss, 20 kHz | 0.5 x V x I x (t_on + t_off) x f = 0.5 x 14 x 9.5 x 50 ns x 20 kHz | 0.07 W | 0.25 W total |
| D7 freewheel loss | Vf x I x (1-D) = 0.5 x 9.5 x 0.2 | 0.95 W | 0.87-0.94 W |
| R22 shunt loss | I^2 x R = 9.5^2 x 5 mohm | 0.45 W | 0.44-0.46 W |
| Q3 loss | I^2 x Rds x D = 9.5^2 x 4.3 mohm x 0.8 | 0.31 W | 0.28-0.37 W |
| Q1 drain peak | battery + ringing from 15 nH loop inductance | - | 32 V (rating 60 V) |
| Gate voltage | VDRV, see section 5 | - | 13.0-13.9 V with the old 100 ohm |

Everything here has plenty of margin. At 100 % duty and 10 A the numbers are Q1 0.25 W, D7 0 W, shunt
0.5 W, Q3 0.43 W.

**Current sense.** 5 mohm x gain 20 = 0.1 V per amp; full scale is 3.1 V / 0.1 = 31 A. Simulated: 0.949 V
for 9.49 A, 0.942 V for 9.42 A, 0.958 V for 9.58 A - within 0.1 % of the true average. The R23/C19 filter
corner is 1 / (2 x pi x 1 k x 100 nF) = 1.6 kHz, so it only smooths PWM well above that:

| PWM | Ripple at the ADC pin |
|---|---|
| 500 Hz | 0.61 V p-p |
| 1 kHz | 0.29 V p-p |
| 5 kHz | 0.02 V p-p |
| 20 kHz | 0.001 V p-p |

At 1 kHz and below the firmware must average samples over whole PWM periods.

**Bulk capacitor ripple current - the main finding (rev D: two capacitors, PWM 1 kHz max).**
A chopper draws pulses from the supply; the AC part is I x sqrt(D x (1-D)) = 9.5 x sqrt(0.16) = 3.8 A rms
at 80 % duty (worst case is 50 % duty: 0.5 x I). Whether the battery or the on-board capacitors supply it
depends on frequency, because the harness is an inductor. Harness and capacitors resonate at
1 / (2 x pi x sqrt(L x C)) = 1 / (2 x pi x sqrt(3 uH x 212 uF)) = 6.3 kHz with two 100 uF + ceramics.

*The rating.* EEHZA1H101P (Panasonic ZA datasheet copy): 100 uF 50 V, **6.3 x 5.8 mm (D case)**, 2.0 A rms
at 100 kHz / 105 C, ESR 28 mohm. The rating falls at low frequency. Panasonic's correction factors for
47-150 uF parts:

| Frequency | 100-200 Hz | 200-500 Hz | 0.5-1 kHz | 1-2 kHz | 2-3 kHz | 3-5 kHz | 5-10 kHz | 10-15 kHz | 15-20 kHz | 20-50 kHz | 50-100 kHz | 100 kHz+ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Factor | 0.15 | 0.25 | 0.30 | 0.45 | 0.50 | 0.60 | 0.65 | 0.75 | 0.80 | 0.85 | 0.90 | 1.00 |

*How the capacitor current was judged.* The capacitor current is not a sine wave: most of it sits in
harmonics near the 6 kHz harness resonance, not at the PWM frequency. So the simulated current of one
capacitor was split into its first 40 harmonics (LTspice `.four`), each harmonic divided by the correction
factor for its own frequency, and the results added as squares (heating adds):
I_equivalent = sqrt( sum( (I_k / K(f_k))^2 ) ), compared with the 2.0 A rating. Script: `sim/ripple_equiv.py`.

| Rev D, two 100 uF, 10 A pump | Per-capacitor current | Equivalent at 100 kHz | Rating | VBAT ripple |
|---|---|---|---|---|
| 250 Hz | 0.11 A rms | - | 2.0 A | 0.6 V p-p |
| 500 Hz | 0.63-0.68 A rms | 0.99 A | 2.0 A | 1.4 V p-p |
| **1 kHz** | 0.95-1.01 A rms | **1.45 A (73 % of rating)** | 2.0 A | 1.6 V p-p |

Rev C had one capacitor, on a footprint that was wrong for it (10 mm instead of 6.3 mm). Simulated with
one capacitor it carried 1.1 A at 500 Hz, 1.7 A at 1 kHz, 4.6 A at 5 kHz and 3.6 A at 20 kHz. My first
reading ("fine up to 1 kHz") compared those against the 100 kHz rating, which was wrong; judged against
the frequency-corrected rating it was overloaded from about 500 Hz up.

**Result: pump PWM 100 Hz to 1 kHz.** Below about 250 Hz the battery carries nearly all the ripple. Above
1 kHz the capacitors take more and more of it, and 2-10 kHz sits on the harness resonance - do not use it.
20 kHz would need three or four of these capacitors. The 1-2 V of ripple on VBAT does not reach the logic
(it sits behind D2 and the regulator), but the 12 V monitor sees it, so average that reading.
Firmware should also ramp the pump duty up over about 0.5 s: cheap pumps can draw 15-20 A for a moment
when started at full duty, which wears the 15 A fuse.

### 2. Solenoid output (`solenoid.cir`)

| Quantity | Math | Hand | Simulated |
|---|---|---|---|
| On current | V / R = 13.8 / 6.9 | 2.0 A | 1.98 A |
| Pull-in rise to 90 % | 2.3 x L / R = 2.3 x 30 mH / 6.9 | 10 ms | 9.8 ms |
| Q2 loss | I^2 x Rds = 2^2 x 2.5 mohm | 10 mW | 10 mW |
| SOL_N at turn-off | battery + D10 forward drop | ~14.3 V | 14.2 V (0.45 V above battery) |
| Current decay to 10 % | about 2.3 x L / R, shortened by the diode drop | ~10 ms | 9.1 ms |
| Stored energy | 0.5 x L x I^2 = 0.5 x 30 mH x 2^2 | 60 mJ | 3 mJ of it ends up in D10, the rest in the coil |

Works. The valve releases about 10 ms after the pin goes low, which is the normal cost of a plain flyback
diode and is fine for an on/off valve.

### 3. Reverse battery (`reverse.cir`)

Battery connected backwards at -14 V: Q3's gate and source both sit at 0 V, so it is off and its body
diode is reverse-biased. Simulated: board rail 0 V (-66 uV worst case), current 0, Q3 blocking 14 V of its
40 V rating. Connected correctly: the gate is pulled to ground through R27 and D11 clamps gate-source to
-9.9 V; Q3 drops 13 mV at 2.7 A (4.6 mohm).

### 4. Sensor inputs (`sensor.cir`)

| Quantity | Math | Hand | Simulated |
|---|---|---|---|
| Divider ratio | 18k / (10k + 18k) | 0.6429 | 0.6429 |
| 5 V at the pin | 5 x 0.6429 | 3.214 V | 3.214 V |
| Source resistance | 10k in parallel with 18k | 6.43 k | - |
| Filter corner | 1 / (2 x pi x 6.43 k x 100 nF) | 248 Hz | - |
| Settling to 90 % | 2.3 x 6.43 k x 100 nF | 1.48 ms | 1.48 ms |
| Sensor wire shorted to +14 V | (14 x 0.6429 - 3.97) / 6.43 k into the pin's clamp diode | 0.78 mA | 0.78 mA |
| Sensor wire at -14 V | same idea, into the ground clamp | ~1.3 mA | 1.29 mA |

Fault currents of about 1 mA are within what an ESP32 pin tolerates, so a wiring mistake should not kill
the module. The 12 V monitor behaves the same way: in a load dump its pin reaches 3.6-3.8 V with under
20 uA of clamp current.

### 5. Gate-driver supply (`vdrv.cir`, `vdrv_680.cir`) - why R16 changed

VDRV is VIN through R16, clamped by the 15 V zener D6. VIN is the battery less about 0.5 V (F1 + D2).

Zener current = (VIN - Vz) / R16 - load current. At a 24 V jump start with R16 = 100 ohm:
(23.5 - 15.5) / 100 = 80 mA, so D6 dissipates 80 mA x 15.5 V = 1.2 W and R16 8 V x 80 mA = 0.67 W.
D6 is a 0.4 W SOD-123 and R16 a 0.125 W 0805 - both would overheat if the jump start lasted a minute.

With R16 = 680 ohm: (23.5 - 15.1) / 680 = 12.4 mA, less 3 mA load, so D6 takes 0.15 W and R16 0.11 W.

The cost is voltage drop under load. The driver draws its quiescent current plus gate charge x frequency
(71 nC x 20 kHz = 1.4 mA per channel); the simulation assumes 3 mA total, the worst case at 20 kHz:

| Supply | R16 = 100 ohm | R16 = 680 ohm |
|---|---|---|
| 9 V (cranking) | VDRV 8.5 V | 6.7 V |
| 13.8 V | 13.2 V | 11.5 V |
| 16 V | 15.0 V, D6 0.06 W | 13.7 V, D6 idle |
| 24 V | 15.5 V, **D6 1.2 W, R16 0.67 W** | 15.1 V, D6 0.15 W, R16 0.11 W |

At 1 kHz PWM the load is about 1 mA, so the drop is about 0.7 V instead of 2 V and the gate sees about
8 V even at 9 V supply. Q1's on-resistance is specified at 10 V gate drive; at 6.7 V it will be somewhat
higher, which only matters while cranking with fast PWM.

### 6. Load dump (`dump.cir`, `dump_fix.cir`) - why D1 changed

Two cases: a suppressed dump (clamped alternator: 35 V peak behind 1 ohm, about 100 ms) and the
unsuppressed ISO 16750-2 test A pulse (101 V behind 2 ohm).

A TVS's current is roughly (source voltage - clamp voltage) / source resistance, and its heating is
clamp voltage x current. With D1 = SMBJ22A (breaks down at 25.6 V) and D8 = SMCJ24A (28.1 V), the small
D1 conducted first: (29.0 V on VBAT - 0.45 V in D2 - 25.6 V) / (0.5 ohm F1 + 0.58 ohm) = 2.7 A, about
65 W, in a part rated 600 W for 1 ms and only some tens of watts for 100 ms.

| Suppressed dump, 35 V / 1 ohm | D1 = SMBJ22A | D1 = SMBJ24A (now fitted) |
|---|---|---|
| VBAT peak | 29.0 V | 29.4 V |
| VIN peak (regulator limit 32 V) | 27.2 V | 28.7 V |
| D8 (SMC, 1500 W class) | 68 W peak, 1.0 J | 113 W peak, 2.5 J |
| D1 (SMB, 600 W class) | **65 W peak, 2.2 J** | 17 W peak, 0.3 J |
| D6 zener peak | 1.8 W (R16 100 ohm) | 0.27 W (R16 680 ohm) |

With the change the big TVS does the work and VIN still stays under the regulator's limit. The polyfuse F1
is modelled as a fixed 0.5 ohm; in reality it heats and limits the current further. Part tolerance matters:
a low-end D1 (26.7 V) with a high-end D8 (29.5 V) would shift some energy back to D1.

| Unsuppressed dump, 101 V / 2 ohm | D1 = SMBJ22A | D1 = SMBJ24A |
|---|---|---|
| VBAT peak | 34.7 V | 35.3 V |
| VIN peak | 30.1 V | 32.0 V |
| D8 | 783 W peak, 30 J | 868 W peak, 36 J |
| D1 | 224 W peak, 12 J | 167 W peak, 6.7 J |

**The board does not survive an unsuppressed load dump.** About (101 - 35) / 2 = 33 A flows for tens of
milliseconds and D8 would have to absorb 30 J or more, far beyond an SMC part. Surviving that needs a
dedicated load-dump TVS (SM8S class), which is not fitted. It only matters on a vehicle whose alternator
is not internally clamped, and only if the battery is disconnected while charging hard.

### Summary

| Circuit | Verdict |
|---|---|
| Pump switch, freewheel diode, shunt, reverse FET | Good, large margins at 10 A |
| Current sense | Accurate; average in firmware at low PWM frequency |
| Bulk capacitors (two, rev D) | OK from 100 Hz to 1 kHz PWM (73 % of rating at 1 kHz) |
| Solenoid output | Good |
| Reverse battery | Good |
| Sensor inputs | Good, survive shorts to battery |
| Gate-driver supply | Fixed (R16 680 ohm) |
| Load dump, clamped alternator | Fixed (D1 SMBJ24A) |
| Load dump, unclamped alternator | Not protected |
| 5 V regulator | Not simulated |

## 3D models

- XIAO ESP32-S3: Seeed's official STEP (`3dmodels/XIAO-ESP32S3.step`).
- AMPSEAL header: TE's official STEP for 776261-1 (`3dmodels/TE_776261-1.step`), with TE's 2D DXF beside it.
  (The earlier right-angle footprint, 776267, is still in `WaterMeth.pretty` if you want to go back.)

## Building it

- Every part has its reference and its value on the front silkscreen (values in short form: 2k49 = 2.49k,
  4k7 = 4.7k, 4u7H = 4.7 uH). In the tightest spots around U3 and U1 a few value labels touch their
  neighbours; `outputs/assembly-drawing.pdf` shows every value at its part, and the BOM lists them.
- **Order 2 oz copper.** The 10 A pump rating assumes it.
- The XIAO is soldered by its edge castellations; the pads underneath it are not needed.
- Q1 may not switch fully while cranking (battery below ~7 V).
- Pump and solenoid short-circuit protection is the fuse only; firmware should also cut the pump on
  over-current using the D8 reading.
- The layout was placed and routed by script. It passes KiCad's DRC with no electrical errors, no
  unconnected nets and no schematic mismatches, but it has not been built - review it in KiCad first.

## Files

- `WaterMethController.kicad_sch` + `connector / power / mcu / sensors / pump / solenoid .kicad_sch`
- `WaterMethController.kicad_pcb`, `WaterMeth.pretty/` (project footprints), `3dmodels/`
- `outputs/` - schematic PDF, Gerbers + drill (also zipped), BOM, placement file, assembly drawing, renders,
  ERC/DRC reports
- `sim/` - LTspice netlists (plus `ripple_equiv.py` for the capacitor rating check), generic part models, measurement logs and `RESULTS.md` (see "Simulation")
- `scripts/` - the generator. `design.py` is the circuit, `layout.py` the placement and pours, `gen_sch.py`
  draws the schematic and checks it against `design.py`, `gen_pcb.py` places and routes the board.
  Run with KiCad's Python: `make_footprints.py`, `gen_sch.py`, then `gen_pcb.py`. Then `sh scripts/export.sh`
  re-runs ERC/DRC and re-exports everything in `outputs/`.
  **Regenerating overwrites manual edits made in KiCad, and KiCad must be closed while the scripts run.**
- The tools themselves live in the shared toolkit `../pcbkit/` (see its README). This project keeps only
  what describes this board: `design.py`, `layout.py`, `parts_catalog.py`, `gen_sch.py`, `make_footprints.py`
  and `silk_labels.json`. `gen_pcb.py`, `update_sch.py`, `save_labels.py`, `make_order_bom.py` and
  `export.sh` are two-line wrappers that run the pcbkit version on this project. The routing settings that
  used to be inside `gen_pcb.py` (wide/power nets, routing order, XIAO escape lanes) are now at the end of
  `layout.py`. Switching over (Nov 2026) was checked by regenerating the board into a copy: every track, via,
  pour, part, pad and label came out identical to the board in this folder.

### Moving silkscreen labels by hand

The generator places every reference and value label automatically. A few end up crowded (it reports
them as "value labels that overlap something"). To fix one so it stays fixed:

1. Open the board in KiCad and drag the labels where you want them (click a label, press M, place it).
   Value labels belong to their part, so they move with it.
2. Save and **close KiCad**.
3. Run `python scripts/save_labels.py` with KiCad's Python. That records every label's position, relative
   to its part, in `scripts/silk_labels.json`. Give part names (`save_labels.py R16 C14`) to record only
   those.
4. From now on `gen_pcb.py` puts those labels back exactly there, even if the part itself is moved in
   `layout.py`. Labels not in the file are still placed automatically, avoiding the saved ones.

To hand a label back to the automatic placer: `python scripts/save_labels.py --forget R16`.
Silkscreen text stays at 0.8 mm, the smallest the board rules allow.

Board text that is not a part label (the back-side title, notes, easter eggs) lives in `scripts/layout.py`.
Text edited by hand in KiCad goes in `SILK_TEXT_EXACT` there, which places it exactly as written.

### The schematic is hand-tidied: do not redraw it

The schematic was first drawn by `gen_sch.py`, then tidied by hand in KiCad. Since then the KiCad files are
the master copy, and `SCHEMATIC_IS_MASTER.txt` in the project folder stops `gen_sch.py` from redrawing
them (it exits with a message instead).

To bring a design change (new part number, value, footprint) into the schematic, change `design.py` /
`scripts/parts_catalog.py` as usual, save and close the schematic editor, then run:

    python scripts/update_sch.py           # updates the fields in place, then checks
    python scripts/update_sch.py --check   # check only (export.sh runs this too)

It changes only the Value, Footprint, Manufacturer, MPN and Description text of each symbol, matched by
reference; positions, wires, labels and notes are left exactly as drawn. It then checks that every part in
`design.py` is on the schematic once, that each uses the library symbol `design.py` names, and that the drawn
wires give exactly the nets in `design.py`. Anything else it reports as a PROBLEM to fix by hand in KiCad
(for example, a part that changed symbol: right-click it > Change Symbol). `gen_sch.py --force` redraws from
scratch and throws the hand layout away.

## Automatic checks (pcbkit, November 2026)

`sh scripts/export.sh` now also writes the reports below; `outputs/index.html` shows them all on one page.
`scripts/electrical.py` gives the real voltages (including the simulated load dump), currents and heat sources.

- `outputs/ratings-report.md`: every pin against its datasheet limits (`pcbkit/facts.json`, 18 parts checked
  against their PDFs). Nothing is over a rating. The check found two problems, fixed on the same day:
  - R16 (680R) was 0805 and reached 95 % of its power rating at a 24 V jump start (106 % of its derated rating at
    85 C). It is now 1206 (RC1206FR-07680RL): 53 %.
  - The sensor pull-ups R2, R5 and R10 (2.49k) were 0805 and would overheat with a sensor wire shorted to the
    battery during a 24 V jump start. They are now 1206 (RC1206FR-072K49L): 93 % in that worst case. They moved
    0.5 mm toward the board edge to clear the series resistors.
- `outputs/review-report.md`: four decoupling capacitors are 5.6-7 mm from their IC pin (aim < 5 mm). This is
  minor and needs no change.
- `outputs/thermal-report.md`: at 85 C ambient Q3 runs at about 146 C and D7 at about 128 C, both within their
  limits. Q3's figure uses the datasheet's minimum-copper value; its pours make it cooler.
- `outputs/track-report.md`: no track is too narrow. VBAT and PUMP_N rely on their copper pours, so check by eye.
- `outputs/harness.md`: pin 3 (pump + / solenoid +) and pin 5 (power ground) each carry about 12.5 A on one
  AMPSEAL contact. The contacts take 16 AWG at most, which is fine for a short run, but not much margin.
- `firmware/pins.h` and `firmware/bringup/bringup.ino`: pin numbers and scale factors generated from the design.
- `outputs/bringup-checklist.md`, `outputs/WaterMethController.step`, `outputs/enclosure.scad`.
