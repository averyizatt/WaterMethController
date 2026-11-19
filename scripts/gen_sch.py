"""Draw the WaterMethController schematic (the engine is pcbkit/kit/schkit.py).

NOTE: the schematic has since been tidied by hand and is the master copy (SCHEMATIC_IS_MASTER.txt), so this
only runs with --force.  It is kept as the record of how the pages were first drawn, and as an example.
"""
import _pcbkit  # noqa: F401  (puts pcbkit/kit on the path)
from schkit import *  # noqa: F401,F403

pages = []

# ====================================================================== 2  connector, fuse, clamp
pg, sh = new_page(0)
pg.place("J1", 45.72, 96.52, 0, ref_at=(0, -22.0), val_at=(0, -19.8))
for n in range(1, 15):
    pin = "J1.%d" % n
    x, y = pg.pins[pin]
    pg.wire(pin, (x - 5.08, y))
    pg.label((x - 5.08, y), design.J1_PINS[str(n)], 180)
    pg.text(design.J1_FUNCTION[str(n)], 52.0, y - 1.1, size=1.3)
Y = 58.42
pg.label((111.76, Y), "VBAT_IN", 180)
pg.wire((111.76, Y), (116.84, Y))
pg.flag((116.84, Y))
# reverse-battery MOSFET: drain towards the battery, source towards the load, gate to ground through R27
pg.place("Q3", 127.0, Y + 2.54, 90, ref_at=(0, -9.5), val_at=(0, -7.3))
pg.wire((116.84, Y), "Q3.2")
gx, gy = pg.pins["Q3.1"]
pg.place("F3", 152.4, Y, 90)
pg.wire("Q3.3", (139.7, Y), "F3.1")
pg.place("D11", 139.7, Y + 7.62, 270)
pg.tap((139.7, Y), "D11.1")
pg.wire("D11.2", (139.7, gy + 5.08), (gx, gy + 5.08), "Q3.1")
pg.place("R27", gx, gy + 11.43)
pg.tap((gx, gy + 5.08), "R27.1")
pg.gnd("R27.2")
pg.wire("F3.2", (170.18, Y), (182.88, Y), (193.04, Y), (203.2, Y), (213.36, Y), (228.6, Y))
pg.label((228.6, Y), "VBAT", 0)
pg.place("D8", 170.18, Y + 10.16, 270)
pg.tap((170.18, Y), "D8.1")
pg.gnd("D8.2")
shunt_to_gnd(pg, "C15", 182.88, Y)
shunt_to_gnd(pg, "C24", 193.04, Y)
shunt_to_gnd(pg, "C22", 203.2, Y)
shunt_to_gnd(pg, "C23", 213.36, Y)
pg.flag((254.0, Y + 5.08))
pg.gnd((254.0, Y + 5.08))
pg.text("Battery in  ->  reverse-protection MOSFET  ->  15 A fuse  ->  fused rail VBAT (pump +, solenoid +, logic)", 111.76, Y - 14.0, size=1.4)
for i, h in enumerate(("H1", "H2", "H3", "H4")):
    pg.place(h, 132.08 + 12.7 * i, 127.0)
pages.append((pg, sh))

# ====================================================================== 3  5 V supply
pg, sh = new_page(1)
Y = 68.58
pg.label((25.4, Y), "VBAT", 180)
pg.place("F1", 38.1, Y, 90)
pg.wire((25.4, Y), "F1.1")
pg.place("D2", 60.96, Y, 180)                       # anode (pin 2) on the left
pg.wire("F1.2", (48.26, Y), "D2.2")
pg.tap((48.26, Y), (48.26, Y - 7.62))
pg.label((48.26, Y - 7.62), "VFUSE", 90)
pg.place("U1", 134.62, Y + 2.54, ref_at=(-7.6, -9.5), val_at=(-7.6, -7.3))
pg.wire("D2.1", (71.12, Y), (78.74, Y), (91.44, Y), (104.14, Y), (111.76, Y), (119.38, Y), "U1.3")
pg.flag((71.12, Y))
pg.place("D1", 78.74, Y + 10.16, 270)
pg.tap((78.74, Y), "D1.1")
pg.gnd("D1.2")
shunt_to_gnd(pg, "C1", 91.44, Y)
shunt_to_gnd(pg, "C2", 104.14, Y)
pg.tap((111.76, Y), (111.76, Y - 7.62))
pg.label((111.76, Y - 7.62), "VIN", 90)
pg.tap((119.38, Y), (119.38, Y + 5.08), "U1.2")       # EN tied to VIN
pg.gnd("U1.4")
# switch node, bootstrap, inductor
pg.place("L1", 175.26, Y, 90)
pg.wire("U1.5", (165.1, Y), "L1.1")
pg.place("C3", 157.48, Y + 6.35)
pg.wire("U1.6", "C3.1")
pg.wire("C3.2", (165.1, Y + 10.16), (165.1, Y))
pg.junction((165.1, Y))
# 5 V rail, output caps, feedback
pg.wire("L1.2", (185.42, Y), (195.58, Y), (208.28, Y), (220.98, Y), (231.14, Y))
pg.wire("U1.1", (149.86, Y + 5.08), (149.86, Y + 22.86), (185.42, Y + 22.86), (185.42, Y))
pg.junction((185.42, Y))
shunt_to_gnd(pg, "C4", 195.58, Y)
shunt_to_gnd(pg, "C5", 208.28, Y)
pg.flag((220.98, Y))
pg.rail("+5V", (231.14, Y))
# second row: MCU feed, LED, sensor rail
Y = 139.7
pg.rail("+5V", (30.48, Y))
pg.place("D3", 43.18, Y, 180)
pg.wire((30.48, Y), "D3.2")
pg.wire("D3.1", (58.42, Y), (73.66, Y))
shunt_to_gnd(pg, "C6", 58.42, Y)
pg.label((73.66, Y), "+5V_MCU", 0)
pg.rail("+5V", (104.14, Y))
pg.place("R1", 114.3, Y, 90)
pg.wire((104.14, Y), "R1.1")
pg.place("D4", 129.54, Y, 180)
pg.wire("R1.2", "D4.2")
pg.wire("D4.1", (139.7, Y))
pg.gnd((139.7, Y))
pg.rail("+5V", (165.1, Y))
pg.place("F2", 175.26, Y, 90)
pg.wire((165.1, Y), "F2.1")
pg.place("D9", 190.5, Y, 180)
pg.wire("F2.2", "D9.2")
pg.wire("D9.1", (205.74, Y), (220.98, Y))
shunt_to_gnd(pg, "C7", 205.74, Y)
pg.label((220.98, Y), "+5V_SENS", 0)
pg.text("to XIAO 5 V pin", 60.0, Y - 8.0, size=1.3)
pg.text("power LED", 108.0, Y - 8.0, size=1.3)
pg.text("fused, diode-isolated sensor supply", 168.0, Y - 8.0, size=1.3)
pages.append((pg, sh))

# ====================================================================== 4  controller + CAN
pg, sh = new_page(2)
pg.place("U4", 78.74, 91.44, ref_at=(-19.0, -20.5), val_at=(-19.0, -18.3))
for num, net in (("1", "IAT1_ADC"), ("2", "IAT2_ADC"), ("3", "VBAT_ADC"), ("4", "PRESS_ADC"), ("5", "VSENS_ADC"),
                 ("6", "SOL_CTRL"), ("7", "LEVEL_SIG")):
    x, y = pg.pins["U4." + num]
    pg.wire("U4." + num, (x - 5.08, y))
    pg.label((x - 5.08, y), net, 180)
for num, net in (("14", "+5V_MCU"), ("9", "ISENSE_ADC"), ("8", "PUMP_PWM")):
    x, y = pg.pins["U4." + num]
    pg.wire("U4." + num, (x + 5.08, y))
    pg.label((x + 5.08, y), net, 0)
for num in ("15", "16", "17", "19", "20", "21", "22", "23", "25"):
    pg.nc("U4." + num)
x, y = pg.pins["U4.13"]
pg.wire("U4.13", (x + 20.32, y))
pg.gnd((x + 20.32, y), 0)
x, y = pg.pins["U4.12"]
pg.wire("U4.12", (x + 7.62, y), (x + 12.7, y))
pg.flag((x + 7.62, y))
pg.rail("+3V3", (x + 12.7, y))
x, y = pg.pins["U4.18"]
pg.wire("U4.18", (x, y - 2.54))
pg.power("GND", (x, y - 2.54), 180)
pg.gnd("U4.24")
# CAN transceiver
pg.place("U2", 187.96, 99.06, ref_at=(3.0, -13.5), val_at=(3.0, -11.3))
tx, rx = pg.pins["U2.1"], pg.pins["U2.4"]
x10, y10 = pg.pins["U4.10"]
x11, y11 = pg.pins["U4.11"]
pg.wire("U4.10", (144.78, y10), (144.78, tx[1]), "U2.1")           # CAN_TX
pg.wire("U4.11", (152.4, y11), (152.4, rx[1]), "U2.4")             # CAN_RX
pg.text("CAN_TX", 122.0, y10 - 2.2, size=1.2)
pg.text("CAN_RX", 122.0, y11 - 2.2, size=1.2)
x, y = pg.pins["U2.3"]
pg.wire("U2.3", (x, y - 2.54), (x + 17.78, y - 2.54))
pg.junction((x, y - 2.54))
pg.rail("+5V", (x, y - 2.54))
pg.place("C16", x + 17.78, y + 5.08)
pg.wire((x + 17.78, y - 2.54), "C16.1")
pg.gnd("C16.2")
x, y = pg.pins["U2.5"]
pg.wire("U2.5", (x - 5.08, y), (x - 5.08, y + 12.7))
pg.place("C13", x - 5.08, y + 16.51)
pg.gnd("C13.2")
pg.tap((x - 5.08, y + 7.62), (x - 15.24, y + 7.62))
pg.rail("+3V3", (x - 15.24, y + 7.62))
x, y = pg.pins["U2.8"]
pg.wire("U2.8", (x - 2.54, y), (x - 2.54, y + 5.08))
pg.gnd((x - 2.54, y + 5.08), 0)
pg.gnd("U2.2")
ch, cl = pg.pins["U2.7"], pg.pins["U2.6"]
pg.wire("U2.7", (218.44, ch[1]), (226.06, ch[1]), (259.08, ch[1]))
pg.label((259.08, ch[1]), "CANH", 0)
pg.wire("U2.6", (246.38, cl[1]), (251.46, cl[1]), (259.08, cl[1]))
pg.label((259.08, cl[1]), "CANL", 0)
# termination: CANH - 120R - jumper - CANL
pg.place("R15", 218.44, ch[1] - 10.16, 180)
pg.tap((218.44, ch[1]), "R15.1")
pg.place("JP4", 241.3, ch[1] - 20.32, 180, ref_at=(0, -7.0), val_at=(0, -4.8))
j1, j2 = pg.pins["JP4.1"], pg.pins["JP4.2"]
pg.wire("R15.2", (218.44, j1[1]), "JP4.1")
pg.wire("JP4.2", (231.14, j2[1]), (231.14, j2[1] - 5.08), (251.46, j2[1] - 5.08), (251.46, cl[1]))
pg.junction((251.46, cl[1]))
# ESD diode
pg.place("D5", 236.22, cl[1] + 15.24, ref_at=(4.0, 3.5), val_at=(4.0, 5.7))
d1, d2 = pg.pins["D5.1"], pg.pins["D5.2"]
pg.tap((226.06, ch[1]), (226.06, d1[1]), "D5.1") if abs(d1[0] - 226.06) > 0.01 else pg.tap((226.06, ch[1]), "D5.1")
pg.tap((246.38, cl[1]), (246.38, d2[1]), "D5.2") if abs(d2[0] - 246.38) > 0.01 else pg.tap((246.38, cl[1]), "D5.2")
pg.gnd("D5.3")
pg.text("fit jumper = 120 ohm termination", 222.0, ch[1] - 36.0, size=1.3)
pages.append((pg, sh))

# ====================================================================== 5  sensor inputs
pg, sh = new_page(3)


def channel(bx, by, name, rpu, rs, rd, c, note, out=None):
    pg.label((bx, by), name + "_IN", 180)
    pg.place(rs, bx + 35.56, by, 90)
    pg.wire((bx, by), (bx + 15.24, by), rs + ".1")
    pg.wire(rs + ".2", (bx + 50.8, by), (bx + 63.5, by), (bx + 73.66, by))
    pg.label((bx + 73.66, by), out or name + "_ADC", 0)
    shunt_to_gnd(pg, rd, bx + 50.8, by)
    shunt_to_gnd(pg, c, bx + 63.5, by)
    if rpu:
        pg.place(rpu, bx + 15.24, by - 10.16)
        pg.tap((bx + 15.24, by), rpu + ".2")
        x, y = pg.pins[rpu + ".1"]
        pg.wire(rpu + ".1", (x, y - 2.54))
        pg.label((x, y - 2.54), "+5V_SENS", 90)
    pg.text(note, bx + 22.0, by - 24.0, size=1.4)


channel(40.64, 73.66, "IAT1", "R2", "R3", "R4", "C8", "IAT 1  (NTC to ground)")
channel(165.1, 73.66, "IAT2", "R5", "R6", "R7", "C9", "IAT 2  (NTC to ground)")
channel(40.64, 132.08, "PRESS", None, "R8", "R9", "C10", "PRESSURE  (0.5 - 4.5 V sensor)")
channel(165.1, 132.08, "LEVEL", "R10", "R11", "R12", "C11", "TANK LEVEL  (switch to ground, digital)", out="LEVEL_SIG")
by = 177.8
pg.label((40.64, by), "VFUSE", 180)
pg.place("R20", 60.96, by, 90)
pg.wire((40.64, by), "R20.1")
pg.wire("R20.2", (76.2, by), (88.9, by), (99.06, by))
pg.label((99.06, by), "VBAT_ADC", 0)
shunt_to_gnd(pg, "R21", 76.2, by)
shunt_to_gnd(pg, "C17", 88.9, by)
pg.text("12 V MONITOR  (x 0.1304)", 52.0, by - 9.0, size=1.4)
pg.label((165.1, by), "+5V_SENS", 180)
pg.place("R13", 185.42, by, 90)
pg.wire((165.1, by), "R13.1")
pg.wire("R13.2", (200.66, by), (213.36, by), (223.52, by))
pg.label((223.52, by), "VSENS_ADC", 0)
shunt_to_gnd(pg, "R14", 200.66, by)
shunt_to_gnd(pg, "C12", 213.36, by)
pg.text("SENSOR RAIL MONITOR  (x 0.643)", 176.0, by - 9.0, size=1.4)
pages.append((pg, sh))

# ====================================================================== 6  pump driver
pg, sh = new_page(4)
Y = 91.44
pg.place("U3", 71.12, Y + 2.54, ref_at=(3.0, -10.5), val_at=(3.0, -8.3))   # UCC27517A: IN+ sits 2.54 above centre
pg.label((25.4, Y), "PUMP_PWM", 180)
pg.wire((25.4, Y), (45.72, Y), "U3.3")
shunt_to_gnd(pg, "R17", 45.72, Y)
pg.gnd("U3.2")
pg.gnd("U3.4")   # IN- to GND = non-inverting
# gate-driver supply rail
V = Y - 25.4
pg.label((27.94, V), "VIN", 180)
pg.place("R16", 40.64, V, 90)
pg.wire((27.94, V), "R16.1")
vx, vy = pg.pins["U3.1"]
pg.wire("R16.2", (53.34, V), (vx, V), (86.36, V), (99.06, V), (111.76, V))
pg.label((111.76, V), "VDRV", 0)
pg.flag((53.34, V))
pg.tap((vx, V), "U3.1")
pg.place("D6", 86.36, V + 10.16, 270)
pg.tap((86.36, V), "D6.1")
pg.gnd("D6.2")
pg.place("C14", 99.06, V + 10.16)
pg.tap((99.06, V), "C14.1")
pg.gnd("C14.2")
pg.text("VDRV: battery rail clamped to 15 V", 40.0, V - 8.0, size=1.3)
# gate
pg.place("R18", 96.52, Y, 90)
pg.wire("U3.5", "R18.1")
pg.place("Q1", 127.0, Y, ref_at=(6.5, 0.5), val_at=(6.5, 2.7))
pg.wire("R18.2", (111.76, Y), "Q1.1")
shunt_to_gnd(pg, "R19", 111.76, Y)
pg.gnd("Q1.3")
# switch node: drain, freewheel diode, shunt
N = Y - 20.32
dx, dy = pg.pins["Q1.2"]
pg.place("R22", 180.34, N, 270)                     # pin 2 (PUMP_SW) on the left
pg.wire("Q1.2", (dx, N), (152.4, N), (154.94, N), (165.1, N), "R22.2")
pg.place("D7", 152.4, N - 15.24, 270, ref_at=(7.0, -1.2), val_at=(7.0, 1.0))
pg.tap((152.4, N), "D7.3")
pg.tap((154.94, N), "D7.1")
kx, ky = pg.pins["D7.2"]
pg.wire("D7.2", (kx, ky - 3.81))
pg.label((kx, ky - 3.81), "VBAT", 90)
pg.wire("R22.1", (193.04, N), (208.28, N))
pg.label((208.28, N), "PUMP_N", 0)
pg.text("to pump -", 196.0, N - 5.5, size=1.3)
pg.text("freewheel", 158.5, N - 22.0, size=1.3)
# current-sense amplifier
pg.place("U5", 203.2, Y + 12.7, ref_at=(4.0, -6.5), val_at=(4.0, -4.3))
pg.tap((193.04, N), (193.04, pg.pins["U5.8"][1]), "U5.8")
pg.tap((165.1, N), (165.1, pg.pins["U5.1"][1]), "U5.1")
vx, vy = pg.pins["U5.6"]
pg.wire("U5.6", (vx, vy - 5.08), (220.98, vy - 5.08))
pg.junction((vx, vy - 5.08))
pg.rail("+3V3", (vx, vy - 5.08))
pg.place("C18", 220.98, vy + 1.27)
pg.wire((220.98, vy - 5.08), "C18.1")
pg.gnd("C18.2")
g2, g3, g7 = pg.pins["U5.2"], pg.pins["U5.3"], pg.pins["U5.7"]
pg.wire("U5.2", (g2[0], g2[1] + 2.54), (g3[0], g3[1] + 2.54), (g7[0], g7[1] + 2.54), "U5.7")
pg.wire("U5.3", (g3[0], g3[1] + 2.54))
pg.junction((g3[0], g3[1] + 2.54))
pg.gnd((g3[0], g3[1] + 2.54))
ox, oy = pg.pins["U5.5"]
pg.place("R23", 236.22, oy, 90)
pg.wire("U5.5", "R23.1")
pg.wire("R23.2", (248.92, oy), (259.08, oy))
shunt_to_gnd(pg, "C19", 248.92, oy)
pg.label((259.08, oy), "ISENSE_ADC", 0)
pages.append((pg, sh))

# ====================================================================== 7  solenoid driver
pg, sh = new_page(5)
Y = 91.44
pg.place("U6", 71.12, Y + 2.54, ref_at=(3.0, -10.5), val_at=(3.0, -8.3))
pg.label((25.4, Y), "SOL_CTRL", 180)
pg.wire((25.4, Y), (45.72, Y), "U6.3")
shunt_to_gnd(pg, "R24", 45.72, Y)
pg.gnd("U6.2")
pg.gnd("U6.4")   # IN- to GND = non-inverting
vx, vy = pg.pins["U6.1"]
pg.wire("U6.1", (vx, vy - 10.16), (vx, vy - 15.24))
pg.label((vx, vy - 15.24), "VDRV", 90)
pg.tap((vx, vy - 10.16), (vx + 17.78, vy - 10.16))
pg.place("C21", vx + 17.78, vy - 3.81)
pg.wire((vx + 17.78, vy - 10.16), "C21.1")
pg.gnd("C21.2", 1.27)
pg.place("R25", 99.06, Y, 90)
pg.wire("U6.5", "R25.1")
pg.place("Q2", 132.08, Y, ref_at=(6.5, 0.5), val_at=(6.5, 2.7))
pg.wire("R25.2", (114.3, Y), "Q2.1")
shunt_to_gnd(pg, "R26", 114.3, Y)
pg.gnd("Q2.3")
N = Y - 22.86
dx, dy = pg.pins["Q2.2"]
pg.wire("Q2.2", (dx, N), (149.86, N), (167.64, N))
pg.label((167.64, N), "SOL_N", 0)
pg.text("to solenoid -", 152.0, N - 5.5, size=1.3)
pg.place("D10", 149.86, N - 10.16, 270)             # cathode (pin 1) up
pg.tap((149.86, N), "D10.2")
kx, ky = pg.pins["D10.1"]
pg.wire("D10.1", (kx, ky - 3.81))
pg.label((kx, ky - 3.81), "VBAT", 90)
pg.text("flyback", 155.0, N - 12.0, size=1.3)
pages.append((pg, sh))

# ---------------------------------------------------------------------- write sub-sheets + root (index) sheet
write_pages(pages)
root = root_page()
root.text("WATER-METHANOL INJECTION CONTROLLER", 20.32, 17.78, size=3.5, bold=True)
root.text("XIAO ESP32-S3  -  2 x IAT, 250 psi pressure, tank level, PWM pump driver with current sense, 2 A solenoid\n"
          "driver, 12 V monitor, CAN bus, one AMPSEAL 14-way connector, fused and transient-protected.        averyizatt.com",
          20.32, 26.0, size=1.8)
add_sheet_boxes(root, pages)
root.text(design.PINOUT_TEXT, 111.76, 43.18, size=1.7)
root.text("XIAO PINS\nD0   IAT 1 (ADC)\nD1   IAT 2 (ADC)\nD2   12 V sense (ADC, x0.1304)\nD3   Pressure (ADC, x0.643)\n"
          "D4   Sensor 5 V rail (ADC, x0.643)\nD5   Solenoid valve (high = open)\nD6   Tank level switch (digital)\nD7   Pump PWM (high = on)\n"
          "D8   Pump current (ADC, 0.1 V/A)\nD9   CAN TX\nD10  CAN RX",
          111.76, 99.06, size=1.7)
write_root(root, "Water-Methanol Injection Controller")
print("wrote root +", len(pages), "sheets,", len(design.PARTS), "parts")


sys.exit(1 if check_netlist() else 0)
