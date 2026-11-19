# Datasheets - WaterMethController

30 of 43 parts have a datasheet here; 18 checked against it. Rebuilt by `datasheets.py`.

| Refs | MPN | Maker | Datasheet | Checked | Part |
|---|---|---|---|---|---|
| C1 | C3225X7R1H106K250AC | TDK | [link](https://product.tdk.com/system/files/dam/doc/product/capacitor/ceramic/mlcc/catalog/mlcc_commercial_general_en.pdf) | not checked | 10uF 50V |
| C2 C3 C7 C13 C16 C8 C9 C10 C11 C12 C17 C18 C19 | CL21B104KBCNNNC | Samsung Electro-Mechanics | [CL21B104KBCNNNC.pdf](CL21B104KBCNNNC.pdf) | not checked | 100nF 50V |
| C14 C21 | CC0805KKX7R9BB105 | Yageo | [CC0805KKX7R9BB105.pdf](CC0805KKX7R9BB105.pdf) | not checked | 1uF 50V |
| C15 C24 | EEH-ZA1H101P | Panasonic | [link](https://industrial.panasonic.com/cdbs/www-data/pdf/RDD0000/ABA0000C1221.pdf) | not checked | Bulk capacitor for pump PWM ripple current (hybrid polymer,  |
| C22 C23 | GRT31CR61H106KE01L | Murata | [GRT31CR61H106KE01L.pdf](GRT31CR61H106KE01L.pdf) | not checked | 10uF 50V |
| C4 C5 | CL31A226MOHNNNE | Samsung Electro-Mechanics | [CL31A226MOHNNNE.pdf](CL31A226MOHNNNE.pdf) | not checked | 22uF 16V |
| C6 | CC0805KKX5R8BB106 | Yageo | [CC0805KKX5R8BB106.pdf](CC0805KKX5R8BB106.pdf) | not checked | 10uF 25V |
| D1 | SMBJ24A | Littelfuse | [link](https://www.littelfuse.com/media?resourcetype=datasheets&itemid=09A6AE9A-73CB-4AC4-ACAC-E6DAB92AB953&filename=Littelfuse-TVS-Diode-SMBJ-Datasheet) | 2026-11-18: Claude: VRWM 24 V, VBR 26.7 V min, VC 38.9 V at IPP - from series table, re-check vs PDF | Second-stage clamp: keeps VIN under the regulator's 35 V lim |
| D10 | B360AM-13-F | Diodes Incorporated | [B360AM-13-F.pdf](B360AM-13-F.pdf) | 2026-11-18: Claude: 60 V 3 A | Solenoid flyback diode, 60 V 3 A |
| D11 | SZMMSZ5240BT1G | onsemi | [SZMMSZ5240BT1G.pdf](SZMMSZ5240BT1G.pdf) | 2026-11-18: Claude: 10 V 500 mW | Gate-source clamp for Q3 |
| D2 | B340A-13-F | Diodes Incorporated | [B340A-13-F.pdf](B340A-13-F.pdf) | 2026-11-18: Claude: 40 V 3 A | Reverse-polarity protection for the logic supply |
| D3 D9 | MBR140SFT1G | onsemi | [MBR140SFT1G.pdf](MBR140SFT1G.pdf) | 2026-11-18: Claude: 40 V 1 A | Stops USB 5 V back-feeding the board supply |
| D4 | LTST-C171KGKT | Lite-On | [LTST-C171KGKT.pdf](LTST-C171KGKT.pdf) | not checked | Power LED |
| D5 | NUP2105LT1G | onsemi | [NUP2105LT1G.pdf](NUP2105LT1G.pdf) | 2026-11-18: Claude: 24 V working voltage, 350 W 8/20 us | CAN bus ESD protection |
| D6 | BZT52C15-7-F | Diodes Incorporated | [BZT52C15-7-F.pdf](BZT52C15-7-F.pdf) | 2026-11-18: Claude: 370 mW at 25 C ambient (500 mW at 75 C lead) | Keeps the gate-driver supply under 18 V |
| D7 | STPS1045B-TR | STMicroelectronics | [link](https://www.st.com/content/ccc/resource/technical/document/datasheet/3a/48/f3/37/fb/4a/43/df/CD00001539.pdf/files/CD00001539.pdf/jcr:content/translations/en.CD00001539.pdf) | 2026-11-18: Claude: pinout from the KiCad D_Schottky_AKA symbol (anode leads 1 and 3, cathode tab 2) - re-check against the PDF once downloaded | Pump freewheel diode, 45 V 10 A |
| D8 | SMCJ24A | Littelfuse | [link](https://www.littelfuse.com/media?resourcetype=datasheets&itemid=37388813-0D6D-4329-969B-1AA8B7614AC1&filename=Littelfuse-TVS-Diode-SMCJ-Datasheet) | 2026-11-18: Claude: VRWM 24 V, 1500 W 10/1000 us - from series table, re-check vs PDF | Primary load-dump / transient clamp (also blows F3 on revers |
| F1 | 1812L050/60MR | Littelfuse | [link](https://www.littelfuse.com/assetdocs/resettable-ptcs-1812l-datasheet?assetguid=CA5C80CB-504E-4A8A-8E74-0107520A1717) | 2026-11-18: Claude: 0.5 A hold, 60 V max | Resettable fuse for the logic supply |
| F2 | MF-NSMF020-2 | Bourns | [MF-NSMF020-2.pdf](MF-NSMF020-2.pdf) | not checked | Protects the 5 V rail from a shorted sensor wire |
| F3 | 3568 | Keystone Electronics | [3568.pdf](3568.pdf) | not checked | Main fuse: protects the pump circuit and the whole board |
| F3 | 0297015.WXNV | Littelfuse | [link](https://www.littelfuse.com/assetdocs/littelfuse_datasheet_297_mini32v.pdf?assetguid=42c9dd21-a88e-4328-8e67-2f832444faf1) | not checked | 15 A MINI blade fuse for the holder |
| J1 | 1-776261-1 | TE Connectivity | [link](https://www.te.com/commerce/DocumentDelivery/DDEController?Action=srchrtrv&DocNm=1-1773950-7&DocType=Data%20Sheet&DocLang=English&DocFormat=pdf&PartCntxt=1-776261-1) | not checked | Main sealed automotive connector, panel mounted |
| JP4 | 61300211121 | Wurth Elektronik | [link](https://www.we-online.com/components/products/datasheet/61300211121.pdf) | not checked | Fit the jumper to enable the 120 ohm CAN termination |
| JP4 | 60900213421 | Wurth Elektronik | [link](https://www.we-online.com/catalog/datasheet/60900213421.pdf) | not checked | 2.54 mm jumper shunt for CAN termination (fits the Wurth 613 |
| L1 | 74438357047 | Wurth Elektronik | [link](https://www.we-online.com/components/products/datasheet/74438357047.pdf) | not checked | Buck inductor (datasheet value for 5 V out) |
| Q1 Q2 | IPD025N06NATMA1 | Infineon | [IPD025N06NATMA1.pdf](IPD025N06NATMA1.pdf) | 2026-11-18: Claude: TO-252 G pin 1 / D tab+pin 2 / S pin 3 matches Q_NMOS_GDS; VGS +/-20 V; VGS(th) 2.1-3.3 V so it needs the ~10 V+ gate drive; RthJA 40 K/W with 6 cm2 copper | Pump low-side switch, 60 V 2.5 mohm |
| Q3 | IPD50P04P4L11ATMA2 | Infineon | [IPD50P04P4L11ATMA2.pdf](IPD50P04P4L11ATMA2.pdf) | 2026-11-18: Claude: G pin 1 / D pin 2+tab / S pin 3 matches Q_PMOS_GDS; drain to battery, source to load = body diode conducts the right way; VGS is limited to -16 V: the 10 V zener (SZMMSZ5240B) keeps it at -10 V (sim -9.997 V) | Reverse-battery protection MOSFET, -40 V 10.6 mohm P-channel |
| R1 R23 | RC0805FR-071KL | Yageo | [RC0805FR-07.pdf](RC0805FR-07.pdf) | not checked | 1k |
| R2 R5 R10 | RC1206FR-072K49L | Yageo | [link](https://www.mouser.com/catalog/specsheets/YAGEO_PYu_RC_Group_51_RoHS_L_12.pdf) | not checked | 2.49k |
| R27 R3 R6 R8 R11 R13 R19 R26 | RC0805FR-0710KL | Yageo | [RC0805FR-07.pdf](RC0805FR-07.pdf) | not checked | 10k |
| R4 R7 R9 R12 R14 | RC0805FR-0718KL | Yageo | [RC0805FR-07.pdf](RC0805FR-07.pdf) | not checked | 18k |
| R15 | RC0805FR-07120RL | Yageo | [RC0805FR-07.pdf](RC0805FR-07.pdf) | not checked | 120R |
| R16 | RC1206FR-07680RL | Yageo | [link](https://www.mouser.com/catalog/specsheets/YAGEO_PYu_RC_Group_51_RoHS_L_12.pdf) | not checked | 680R |
| R17 R24 | RC0805FR-074K7L | Yageo | [RC0805FR-07.pdf](RC0805FR-07.pdf) | not checked | 4.7k |
| R18 R25 | RC0805FR-0710RL | Yageo | [RC0805FR-07.pdf](RC0805FR-07.pdf) | not checked | 10R |
| R20 | RC0805FR-07100KL | Yageo | [RC0805FR-07.pdf](RC0805FR-07.pdf) | not checked | 100k |
| R21 | RC0805FR-0715KL | Yageo | [RC0805FR-07.pdf](RC0805FR-07.pdf) | not checked | 15k |
| R22 | WSLP25125L000FEA | Vishay Dale | [WSLP25125L000FEA.pdf](WSLP25125L000FEA.pdf) | 2026-11-18: Claude: 5 mohm 3 W 2512 (needs the pad copper) | Pump current shunt |
| U1 | AP63205WU-7 | Diodes Incorporated | [AP63205WU-7.pdf](AP63205WU-7.pdf) | 2026-11-18: Claude: pinout matches (1 FB to the 5 V output for the fixed-5 V part, 2 EN to VIN, 3 VIN, 4 GND, 5 SW, 6 BST); EN may be tied to VIN (35 V rating) | 12 V -> 5 V 2 A buck regulator, fixed 5 V |
| U2 | TCAN1042VDRQ1 | Texas Instruments | [TCAN1042VDRQ1.pdf](TCAN1042VDRQ1.pdf) | 2026-11-18: Claude: V-suffix pinout (VIO on pin 5) matches design and the MCP2562 symbol; STB tied low = normal mode; TXD and STB have internal pull-ups (TXD floating = recessive, bus quiet while the MCU boots); bus pins rated +/-58 V so a short to battery is survivable | CAN FD transceiver, automotive, 3.3 V logic via VIO, STB tie |
| U3 U6 | UCC27517ADBVR | Texas Instruments | [UCC27517ADBVR.pdf](UCC27517ADBVR.pdf) | 2026-11-18: Claude: pinout matches design (1 VDD, 2 GND, 3 IN+, 4 IN- tied to GND = non-inverting, 5 OUT); VIH 2.4 V max so 3.3 V logic drives it; input max not limited by VDD | Low-side MOSFET gate driver, non-inverting (IN- tied to GND) |
| U4 | 113991114 | Seeed Studio | [113991114.pdf](113991114.pdf) | 2026-11-18: Claude: ESP32-S3 GPIOs are not 5 V tolerant (VDD + 0.3 V); 3V3 pin is an output | Controller module |
| U5 | INA240A1DR | Texas Instruments | [INA240A1DR.pdf](INA240A1DR.pdf) | 2026-11-18: Claude: SOIC pinout matches - IN+ (pin 8) on the supply side of the shunt (pump -), IN- (pin 1) on the load side (MOSFET drain), REF1/REF2 to GND = unidirectional 0 V zero, NC to GND allowed | PWM-rejecting current-sense amplifier, gain 20 |
