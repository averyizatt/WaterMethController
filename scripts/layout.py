"""Board outline, part placement, copper zones and silkscreen text (board coordinates, mm).

Origin is the top-left board corner, x to the right, y down.  rot is degrees counter-clockwise.

Floorplan (80 x 73 mm):
  left edge     sensor conditioning: one compact block per input, 12 V monitor below, CAN in the corner
  top centre    XIAO ESP32-S3, USB-C at the top edge
  top right     logic-supply protection and the 5 V buck
  centre        gate driver, pump MOSFET, shunt, fuse, freewheel diode - directly above the power pins
  right edge    solenoid driver
  bottom        AMPSEAL 14-way VERTICAL connector; its 48.8 x 31.4 flange is kept clear of parts and
                overhangs the bottom board edge
"""

BOARD_W, BOARD_H = 80.0, 73.0
DX = -6.0            # everything right of the sensor column was designed 6 mm further right
XO = 23.0 + DX       # XIAO footprint origin x (its left edge)
JX = 39.0 + DX       # x of main-connector pin 1; pins run to JX + 16
R1Y = 58.4            # y of connector pin row 1 (rows 2 and 3 are 4 and 8 mm below)

_RIGHT = {
    "H2": (82.5, 3.5, 0), "H3": (82.5, 69.5, 0),
    "U4": (23.0, 21.5, 0),
    "J1": (39.0, R1Y, 0),
    # sensor 5 V supply protection
    "F2": (51.5, 3.4, 0), "D9": (56.5, 3.4, 180),
    # logic supply: protection + buck (top right)
    "F1": (50.0, 18.5, 0), "D1": (66.0, 16.5, 0),
    "C1": (52.8, 11.0, 180), "C2": (53.0, 7.6, 180), "U1": (58.2, 10.3, 0), "C3": (59.3, 6.4, 90),
    "L1": (63.3, 10.3, 0), "C4": (68.3, 9.0, 0), "C5": (68.3, 11.7, 0),
    "D3": (46.0, 3.4, 0), "C6": (46.0, 6.2, 0), "C19": (46.0, 9.0, 0),
    "D4": (61.4, 3.4, 0), "R1": (65.2, 3.4, 180),
    # pump power stage
    "D7": (48.0, 25.5, 0),
    "Q1": (38.5, 32.7, 0), "R22": (43.1, 41.5, 90),
    "U5": (37.6, 42.1, 270), "C18": (30.0, 43.1, 90), "R23": (32.6, 43.1, 90),
    # solenoid driver (right edge, between the TVS and the connector)
    "U6": (75.5, 36.2, 0), "C21": (79.6, 36.2, 90), "R24": (69.5, 39.6, 0),
    "R25": (74.0, 39.6, 0), "R26": (82.4, 50.0, 270),
    "Q2": (76.1, 48.7, 90), "D10": (64.2, 41.9, 0),
    # gate driver
    "D6": (26.0, 24.3, 180), "C14": (25.0, 26.9, 180), "R16": (29.0, 26.9, 180),
    "U3": (25.6, 30.0, 0), "R18": (29.9, 30.42, 0), "R17": (25.2, 32.9, 0), "R19": (29.9, 32.7, 180),
}
PLACE = {ref: (x + DX, y, rot) for ref, (x, y, rot) in _RIGHT.items()}
PLACE.update({
    "H1": (3.5, 3.5, 0), "H4": (3.5, 69.5, 0),
    # CAN (bottom-left corner)
    "JP4": (3.0, 57.8, 0), "U2": (10.5, 60.5, 0), "C16": (4.0, 64.5, 0), "C13": (13.5, 65.6, 0),
    "D5": (13.0, 55.0, 0), "R15": (9.0, 65.6, 0),
    # battery input chain (final coordinates): connector pins -> Q3 -> F3 -> fused rail
    "Q3": (46.6, 39.2, 270), "F3": (53.5, 30.6, 0), "D11": (53.5, 38.6, 270), "R27": (51.3, 39.0, 270),
    "C15": (72.6, 11.3, 0), "C24": (72.6, 18.8, 0), "D8": (73.0, 30.0, 0), "D2": (51.5, 17.6, 180),
    "C22": (48.6, 22.0, 90), "C23": (51.2, 22.0, 90),        # ceramics at the freewheel diode's battery side
})

# ---- sensor column: one block per input, each part with room for its label above it
#        [Rpu] [Rs ]      pull-up (if any) and series resistor
#        [Rd ] [C  ]      divider resistor and filter capacitor
# rows are 4.3 mm apart so every part has its reference above it and its value below it
BLOCK_Y = {"IAT1": 8.0, "IAT2": 16.8, "PRESS": 25.6, "LEVEL": 34.4, "VBAT": 43.2}


def _block(name, a, b, c, d, x=0.0, y0=None):
    y0 = BLOCK_Y[name] if y0 is None else y0
    if a:
        PLACE[a] = (x + 2.8, y0 + 2.2, 0)    # pin 1 (5 V / input) on the left; 1206, so 0.5 mm further out
    PLACE[b] = (x + 6.9, y0 + 2.2, 0)        # pin 1 (signal) left, pin 2 (ADC) right
    PLACE[c] = (x + 3.3, y0 + 6.5, 180)      # pin 1 right (next to the ADC node), ground on the left
    PLACE[d] = (x + 6.9, y0 + 6.5, 0)        # pin 1 left


_block("IAT1", "R2", "R3", "R4", "C8")
_block("IAT2", "R5", "R6", "R7", "C9")
_block("PRESS", None, "R8", "R9", "C10")
_block("LEVEL", "R10", "R11", "R12", "C11")
_block("VBAT", None, "R20", "R21", "C17")
_block("VSENS", None, "R13", "R14", "C12", x=8.7, y0=38.0)      # sensor-rail monitor, beside the level block
PLACE["C7"] = (3.3, BLOCK_Y["PRESS"] + 2.2, 0)       # sensor-rail decoupling sits in the pressure block's free slot

# ---- copper zones, all rectangles: (net, layer, priority, solid_connection, (x1, y1, x2, y2))
# Under the connector the doubled battery-in pins and the ground pins are linked by strips on BOTH layers.
A = (R1Y - 1.9, R1Y + 2.1)        # y band of pin row 1
B = (R1Y + 1.9, R1Y + 6.1)        # row 2
C_ = (R1Y + 5.9, R1Y + 9.9)       # row 3
_Z = []
for _lay in ("F", "B"):
    # battery in: pin 4 (row 1) + pin 9 (row 2)
    _Z.append(("VBAT_IN", _lay, 2, True, (49.5, A[0], 52.9, A[1])))
    _Z.append(("VBAT_IN", _lay, 2, True, (51.3, B[0], 54.7, B[1])))
    # ground: pin 5 (row 1) + pin 14 (row 3)
    _Z.append(("GND", _lay, 2, True, (53.2, A[0], 58.0, A[1])))
    _Z.append(("GND", _lay, 2, True, (55.0, B[0], 58.0, B[1])))
    _Z.append(("GND", _lay, 2, True, (53.5, C_[0], 58.0, C_[1])))
_Z += [
    # pump return: connector pin 2 up to the shunt
    ("PUMP_N", "F", 2, True, (41.9, 43.4, 44.9, A[1])),
    # switch node: shunt top, MOSFET drain tab, freewheel diode anode leads
    ("PUMP_SW", "F", 2, True, (36.4, 29.6, 44.9, 37.9)),
    ("PUMP_SW", "F", 2, True, (41.3, 35.5, 44.9, 39.6)),
    ("PUMP_SW", "F", 2, True, (41.6, 22.3, 44.9, 29.8)),
    # fused battery rail: riser from pin 3 (pump +), freewheel diode tab, bulk cap, fuse output, TVS, polyfuse
    ("VBAT", "F", 2, True, (46.2, 16.6, 49.0, 22.5)),
    # solenoid switch node: flyback diode anode + MOSFET drain tab (pin 13 is reached by a 1 mm track)
    ("SOL_N", "F", 2, True, (63.5, 43.8, 79.2, 51.1)),
    # battery in: connector strip up to the fuse input
    ("VBAT_IN", "F", 2, True, (49.5, 45.4, 52.9, A[0] + 0.2)),
    # solid ground for the high-current return (MOSFET source, bulk cap, TVS)
    ("GND", "F", 1, True, (28.8, 33.9, 34.9, 39.2)),
]
ZONES = [(n, l, p, s, (x1 + DX, y1, x2 + DX, y2)) for (n, l, p, s, (x1, y1, x2, y2)) in _Z]
A1 = A[1]
ZONES += [   # final coordinates
    # fused rail VBAT: freewheel diode tab + ceramics, fuse output, bulk cap + TVS, riser down to pin 3
    ("VBAT", "F", 2, True, (39.5, 22.3, 65.2, 28.8)),
    ("VBAT", "F", 2, True, (57.0, 26.0, 65.2, 35.6)),
    ("VBAT", "F", 2, True, (64.5, 7.6, 71.4, 31.8)),
    ("VBAT", "F", 2, True, (39.3, 28.6, 42.8, A1)),
    ("VBAT", "B", 2, True, (39.3, 47.0, 42.8, A1)),            # doubled on the bottom layer near the pin
    # between reverse-protection MOSFET and fuse
    ("VBAT_Q", "F", 2, True, (43.2, 29.6, 55.1, 33.0)),
    ("VBAT_Q", "F", 2, True, (43.2, 32.8, 45.6, 35.4)),
    ("VBAT_Q", "F", 2, True, (52.0, 32.8, 55.0, 37.6)),
    # battery in: connector pins up to the MOSFET tab
    ("VBAT_IN", "F", 2, True, (43.5, 36.9, 49.7, 45.6)),
    # pump return doubled on the bottom layer near the pin
    ("PUMP_N", "B", 2, True, (35.9, 47.0, 38.9, A1)),
    ("SOL_N", "F", 2, True, (58.9, 40.9, 61.7, 44.2)),
    ("GND", "F", 1, True, (74.0, 7.6, 79.0, 22.6)),
    ("GND", "F", 1, True, (74.8, 28.2, 79.4, 31.8)),
    # ground pours over everything else
    ("GND", "F", 0, False, (0.4, 0.4, BOARD_W - 0.4, BOARD_H - 0.4)),
    ("GND", "B", 0, False, (0.4, 0.4, BOARD_W - 0.4, BOARD_H - 0.4)),
]

# Hand-placed ground vias (x, y, diameter, drill)
_V = [(x, y, 1.0, 0.5) for y in (36.8, 38.1) for x in (29.7, 30.9, 32.1, 33.3, 34.3)]      # MOSFET source
_V += [(x, y, 1.0, 0.5) for (x, y) in ((83.2, 24.6), (83.5, 43.0), (83.2, 33.8))]
_V += [(23.0 + 6.4, 8.7, 0.6, 0.3), (23.0 + 12.2, 4.9, 0.6, 0.3), (62.0, 47.0, 0.6, 0.3)]    # under the XIAO etc.
GND_VIAS = [(x + DX, y, d, h) for (x, y, d, h) in _V]

# vias that tie the doubled top/bottom power strips together: (net, x, y, diameter, drill)
NET_VIAS = [("VBAT", x, y, 0.8, 0.4) for y in (47.8, 49.4, 51.0) for x in (40.2, 41.9)] + \
           [("PUMP_N", x, y, 0.8, 0.4) for y in (47.8, 49.4, 51.0) for x in (36.6, 38.2)]

# No top-layer routing under the XIAO module (its underside has exposed pads)
KEEPOUT_TOP = [(XO + 2.6, 0.4, XO + 15.2, 21.6)]
# Ground plane only (no signal routing) on the bottom layer:
KEEPOUT_BOT = [(35.5 + DX, 22.0, 61.5 + DX, A[0] - 0.2),      # under the pump power stage
               (9.4, 22.2, 35.5 + DX, 26.2),                  # strip under the gate-driver ground vias
               (8.6, 6.0, 10.6, 56.0)]                        # spine past the sensor blocks

SILK = [  # (text, x, y, size)
    ("IAT1", 12.6, BLOCK_Y["IAT1"] + 4.3, 1.0), ("IAT2", 12.6, BLOCK_Y["IAT2"] + 4.3, 1.0),
    ("PRES", 12.6, BLOCK_Y["PRESS"] + 4.3, 1.0), ("LVL", 12.6, BLOCK_Y["LEVEL"] + 4.3, 1.0),
    ("12V", 12.6, BLOCK_Y["VBAT"] + 4.3, 1.0),
    ("CAN", 3.0, 54.0, 1.0), ("TERM", 3.0, 55.4, 1.0),
    ("averyizatt.com", 72.8, 63.5, 1.0),
    ("WATER-METH CTRL D", 8.0, 1.4, 1.0),
]
PINOUT_J1 = ["J1 CONNECTOR", "1  +5V SENSORS", "2  PUMP -", "3  PUMP+ SOL+ 12V", "4  +12V IN", "5  GROUND",
             "6  CAN H", "7  CAN L", "8  LEVEL SWITCH", "9  +12V IN", "10 IAT 1", "11 IAT 2", "12 PRESSURE / MAP INPUT",
             "13 SOLENOID -", "14 SENSOR GND"]
PINOUT_MCU = ["XIAO ESP32-S3", "D0  IAT 1", "D1  IAT 2", "D2  12V SENSE", "D3  PRESSURE", "D4  5V SENSE",
              "D5  SOLENOID", "D6  LEVEL SW", "D7  PUMP PWM", "D8  PUMP AMPS", "D9  CAN TX", "D10 CAN RX"]
# back silkscreen: (lines, x of the block's left edge as seen from the back, y of first line, text size)
FEATURES = [None,                                  # title: two lines, placed exactly by SILK_TEXT_EXACT below
            "PWM PUMP DRIVER 10A MAX, 1KHZ PWM MAX ",
            "SOLENOID VALVE OUTPUT 12V 2A",
            "2 X IAT TEMPERATURE INPUTS",
            "250 PSI METH NOZZLE PRESSURE INPUT OR MAP SENSOR",
            "TANK LEVEL SWITCH INPUT",
            "12V BATTERY MONITOR",
            "CAN BUS + TERMINATION JUMPER",
            "15A FUSE + LOAD-DUMP CLAMP",
            "REVERSE-BATTERY PROTECTED",
            "ESP32-S3 WIFI / BLE / USB-C"]
SILK_BACK_LISTS = [(PINOUT_J1, 3.0, 8.5, 1.1), (PINOUT_MCU, 39.0, 8.5, 1.1), (FEATURES, 3.0, 46.0, 1.0)]
SILK_BACK = [("averyizatt.com", 24.0, 37.5, 2.2), ("REV D", 22.0, 46.5, 1.2)]
# text edited by hand in KiCad (Nov 2026), reproduced exactly:
# (text, layer, x, y in board coordinates, size, thickness, mirrored, left-justified)
SILK_TEXT_EXACT = [
    ("AUTOMOTIVE WATER-METHANOL \n INJECTION CONTROLLER", "B", 76.95, 45.25, 1.15, 0.21, True, True),
]
# back silkscreen pictures from WaterMeth.pretty: (footprint name, x, y) in front-view board coordinates
SILK_BACK_IMAGES = [("Donut_Logo", 19.0, 55.0)]
# easter eggs: (lines, x, y of the block centre in front-view board coordinates, text size, side)
SILK_EGGS = [
    # tiny line on the back, between the J1 pin list and the feature list
    (["SPRAY AND PRAY"], 66.0, 40.8, 0.8, "B"),
]


# ---- routing settings read by pcbkit/kit/gen_pcb.py
HI_NETS = {"SOL_N", "VBAT"}          # 1.0 mm, amp-level nets: routed first and never ripped up
PWR_NETS = {"VIN", "VFUSE", "+5V", "+5V_MCU", "+3V3", "+5V_SF", "VDRV", "SW", "BST", "GATE", "GATE_DRV"}   # 0.5 mm
ROUTE_FIRST = ("SW", "BST", "GATE", "GATE_DRV", "SOL_GATE", "SOL_GDRV", "+3V3", "VDRV", "VIN", "+5V", "+5V_SENS")
# IC ground pins get their via first, while there is still room right next to them
GND_FIRST = ("U2", "U3", "U5", "U1", "D6", "C13", "C16", "C14", "C18", "D4", "D5",
             "R4", "C8", "R7", "C9", "R9", "C10", "R12", "C11", "R21", "C17", "C7",
             "U6", "C21", "R24", "R26", "C6", "C19", "C22", "C23", "R27", "R14", "C12")
# XIAO GND pad 13 is squeezed between its neighbours: the pour would only leave orphan thermal spokes,
# so it is grounded by its own track and via instead
PADS_NO_ZONE = [("U4", "13")]
# keep a lane free in front of each XIAO edge pad (pins 1-7 face left, 8-14 face right)
ESCAPE_LANES = [("U4", 1, 7, "left"), ("U4", 8, 14, "right")]
NO_VALUE_LABEL = ["U4"]              # the XIAO is labelled by its own silkscreen
GND_ISLAND_IGNORE = ["U4"]           # XIAO underside ground pads need no separate bridge
