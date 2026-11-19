"""Water-methanol injection controller - single source of truth for the circuit.

Each part: ref, symbol (lib:name), value, footprint, {pin: net}, BOM fields.
Pins mapped to None are deliberately not connected.  SHEETS says which schematic page each part is
drawn on and in what order; gen_sch.py places the symbols automatically.

Datasheet checks behind the values (Nov 2026):
  AP63205WU   Diodes DS41326 rev 3-2: pins 1 FB / 2 EN / 3 VIN / 4 GND / 5 SW / 6 BST, VIN 3.8-32 V
              (abs max 35 V DC, 40 V for 400 ms), EN may be tied to VIN (abs max 35 V), 100 nF BST-SW,
              recommended for 5 V out: L = 4.7 uH, CIN = 10 uF, COUT = 2 x 22 uF.
  IPD025N06N  Infineon rev 2.5: 60 V, 90 A, RDS(on) max 2.5 mohm @ VGS 10 V (3.8 mohm @ 6 V),
              VGS(th) 2.1-3.3 V "normal level", VGS max +/-20 V, Qg 71 nC.  Needs a ~10 V gate drive,
              which is why the gate drivers run from the battery rail (clamped to 15 V).
  UCC27517A   TI SLUSBQ0C: 4 A low-side driver, VDD 4.5-18 V (abs max 20 V), UVLO 4.2 V, input VIH 2.4 V max
              independent of VDD.  SOT-23-5: 1 VDD / 2 GND / 3 IN+ / 4 IN- / 5 OUT.  IN- tied to GND = non-inverting;
              floating IN+ holds OUT low.  Uses the FAN3111C symbol for its matching pinout only (the FAN3111C itself has CMOS inputs and is NOT a substitute).  Replaces the MCP1416
              (out of stock Nov 2026), which had a different pinout (1 NC / 2 VDD / 3 IN / 4 GND / 5 OUT).
  STPS1045B   ST 45 V 10 A Schottky, DPAK: both leads anode, tab cathode.
"""

PROJECT = "WaterMethController"
REV = "D"                                  # schematic title blocks
COMPANY = "averyizatt.com  -  Water-Methanol Injection Controller"

R0805 = "Resistor_SMD:R_0805_2012Metric"
R1206 = "Resistor_SMD:R_1206_3216Metric"   # 0.25 W: parts that can see a 24 V jump start (pcbkit ratings check)
C0805 = "Capacitor_SMD:C_0805_2012Metric"
C1206 = "Capacitor_SMD:C_1206_3216Metric"
JP_BRIDGED = "Jumper:SolderJumper-2_P1.3mm_Bridged_RoundedPad1.0x1.5mm"

PARTS = []


def part(ref, sym, value, fp, pins, mpn="", desc=""):
    PARTS.append(dict(ref=ref, sym=sym, value=value, fp=fp, pins=pins, mpn=mpn, desc=desc))


def R(ref, value, a, b, fp=R0805, mpn=""):
    part(ref, "Device:R", value, fp, {"1": a, "2": b}, mpn)


def C(ref, value, a, b, fp=C0805, mpn=""):
    part(ref, "Device:C", value, fp, {"1": a, "2": b}, mpn)


# ---------------------------------------------------------------- main connector + battery input
# TE AMPSEAL 14-way vertical header (776261).  Row 1 = pins 1-5 (inner row), row 2 = pins 6-9, row 3 = pins 10-14.
# One pin per function; battery in is doubled because it carries the pump current.
J1_PINS = {
    "1": "+5V_SENS", "2": "PUMP_N", "3": "VBAT", "4": "VBAT_IN", "5": "GND",
    "6": "CANH", "7": "CANL", "8": "LEVEL_IN", "9": "VBAT_IN",
    "10": "IAT1_IN", "11": "IAT2_IN", "12": "PRESS_IN", "13": "SOL_N", "14": "GND",
}
J1_FUNCTION = {
    "1": "Sensor +5 V", "2": "Pump - (switched)", "3": "Pump + and solenoid + (fused 12 V out)", "4": "+12 V battery in",
    "5": "Ground in (battery negative)",
    "6": "CAN H", "7": "CAN L", "8": "Tank level switch", "9": "+12 V battery in",
    "10": "IAT 1 signal", "11": "IAT 2 signal", "12": "Pressure signal (0.5-4.5 V)", "13": "Solenoid - (switched)",
    "14": "Sensor ground",
}
part("J1", "Connector_Generic:Conn_01x14", "AMPSEAL 14",
     "WaterMeth:TE_AMPSEAL_776261_14P_Vertical", J1_PINS,
     "TE 1-776261-1 gold, vertical (mates with plug 776273-1)", "Main sealed automotive connector, panel mounted")
# reverse-battery protection: P-channel MOSFET in the positive feed.  Right way round its body diode
# conducts, the gate (held at ground through R27) turns it fully on, and D11 limits gate-source to 10 V.
# Reversed, the gate is never pulled below the source, so it stays off and nothing downstream sees -12 V.
part("Q3", "Transistor_FET:Q_PMOS_GDS", "IPD50P04P4L-11", "Package_TO_SOT_SMD:TO-252-2",
     {"1": "RP_GATE", "2": "VBAT_IN", "3": "VBAT_Q"}, "IPD90P04P4L-04",
     "Reverse-battery protection MOSFET, -40 V 10.6 mohm P-channel, logic level")
part("D11", "Device:D_Zener", "10V", "Diode_SMD:D_SOD-123", {"1": "VBAT_Q", "2": "RP_GATE"},
     "BZT52C10", "Gate-source clamp for Q3")
R("R27", "10k", "RP_GATE", "GND")
part("F3", "Device:Fuse", "15A MINI", "Fuse:Fuseholder_Blade_Mini_Keystone_3568", {"1": "VBAT_Q", "2": "VBAT"},
     "Keystone 3568 + 15 A mini blade fuse", "Main fuse: protects the pump circuit and the whole board")
part("D8", "Device:D_TVS", "SMCJ24A", "Diode_SMD:D_SMC", {"1": "VBAT", "2": "GND"},
     "SMCJ24A", "Primary load-dump / transient clamp (also blows F3 on reverse battery)")
# two 6.3 x 5.8 mm hybrid caps share the pump ripple current (2 A rms each at 100 kHz, about 0.9 A at 1 kHz)
for _r in ("C15", "C24"):
    part(_r, "Device:C_Polarized", "100uF 50V", "Capacitor_SMD:CP_Elec_6.3x5.8", {"1": "VBAT", "2": "GND"},
         "EEHZA1H101P", "Bulk capacitor for pump PWM ripple current (hybrid polymer, 28 mohm)")
# ceramics right at the freewheel diode / MOSFET loop take the fast edge current
C("C22", "10uF 50V", "VBAT", "GND", C1206)
C("C23", "10uF 50V", "VBAT", "GND", C1206)
for i in (1, 2, 3, 4):
    part("H%d" % i, "Mechanical:MountingHole", "M3", "MountingHole:MountingHole_3.2mm_M3", {})

# ---------------------------------------------------------------- logic supply: protection + 12 V -> 5 V
part("F1", "Device:Polyfuse", "0.5A 60V", "Fuse:Fuse_1812_4532Metric", {"1": "VBAT", "2": "VFUSE"},
     "1812L050/60MR", "Resettable fuse for the logic supply")
part("D2", "Device:D_Schottky", "B340A", "Diode_SMD:D_SMA", {"2": "VFUSE", "1": "VIN"},
     "SS34", "Reverse-polarity protection for the logic supply")
part("D1", "Device:D_TVS", "SMBJ24A", "Diode_SMD:D_SMB", {"1": "VIN", "2": "GND"},
     "SMBJ24A", "Second-stage clamp: keeps VIN under the regulator's 35 V limit")
C("C1", "10uF 50V", "VIN", "GND", "Capacitor_SMD:C_1210_3225Metric")
C("C2", "100nF 50V", "VIN", "GND")
part("U1", "Regulator_Switching:AP63205WU", "AP63205WU", "Package_TO_SOT_SMD:TSOT-23-6",
     {"1": "+5V", "2": "VIN", "3": "VIN", "4": "GND", "5": "SW", "6": "BST"},
     "AP63205WU-7 (automotive grade: AP63205QWU-7)", "12 V -> 5 V 2 A buck regulator, fixed 5 V")
C("C3", "100nF 50V", "BST", "SW")
part("L1", "Device:L", "4.7uH", "Inductor_SMD:L_Wuerth_MAPI-4030", {"1": "SW", "2": "+5V"},
     "XAL4030-472ME", "Buck inductor (datasheet value for 5 V out)")
C("C4", "22uF 16V", "+5V", "GND", C1206)
C("C5", "22uF 16V", "+5V", "GND", C1206)
part("D3", "Device:D_Schottky", "MBR0540", "Diode_SMD:D_SOD-123", {"2": "+5V", "1": "+5V_MCU"},
     "B5819W", "Stops USB 5 V back-feeding the board supply")
C("C6", "10uF 25V", "+5V_MCU", "GND")
R("R1", "1k", "+5V", "LED_A")
part("D4", "Device:LED", "GREEN", "LED_SMD:LED_0805_2012Metric", {"2": "LED_A", "1": "GND"}, "", "Power LED")
part("F2", "Device:Polyfuse", "0.2A", "Fuse:Fuse_1206_3216Metric", {"1": "+5V", "2": "+5V_SF"},
     "MF-NSMF020-2", "Protects the 5 V rail from a shorted sensor wire")
part("D9", "Device:D_Schottky", "MBR0540", "Diode_SMD:D_SOD-123", {"2": "+5V_SF", "1": "+5V_SENS"},
     "B5819W", "Blocks back-feed if a sensor supply wire is shorted to battery")
C("C7", "100nF 50V", "+5V_SENS", "GND")

# ---------------------------------------------------------------- controller + CAN
part("U4", "Seeed_Studio_XIAO_Series:XIAO-ESP32-S3-SMD", "XIAO ESP32-S3",
     "WaterMeth:XIAO-ESP32-S3-SMD",
     {"1": "IAT1_ADC", "2": "IAT2_ADC", "3": "VBAT_ADC", "4": "PRESS_ADC", "5": "VSENS_ADC",
      "6": "SOL_CTRL", "7": "LEVEL_SIG", "8": "PUMP_PWM", "9": "ISENSE_ADC", "10": "CAN_TX",
      "11": "CAN_RX", "12": "+3V3", "13": "GND", "14": "+5V_MCU",
      "15": None, "16": None, "17": None, "18": "GND", "19": None, "20": None, "21": None,
      "22": None, "23": None, "24": "GND", "25": None},
     "Seeed XIAO ESP32-S3", "Controller module")
part("U2", "Interface_CAN_LIN:MCP2562-E-SN", "TCAN1042V", "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm",
     {"1": "CAN_TX", "2": "GND", "3": "+5V", "4": "CAN_RX", "5": "+3V3", "6": "CANL", "7": "CANH", "8": "GND"},
     "TCAN1042VDRQ1", "CAN FD transceiver, automotive, 3.3 V logic via VIO, STB tied low = always on (MCP2562 symbol used for its identical pinout)")
C("C13", "100nF", "+3V3", "GND")
C("C16", "100nF", "+5V", "GND")
R("R15", "120R", "CANH", "CAN_TERM")
part("JP4", "Connector:Conn_01x02_Pin", "CAN TERM", "Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical",
     {"1": "CAN_TERM", "2": "CANL"},
     "2.54 mm header + shunt", "Fit the jumper to enable the 120 ohm CAN termination")
part("D5", "Device:D_TVS_Dual_AAC", "NUP2105L", "Package_TO_SOT_SMD:SOT-23",
     {"1": "CANH", "2": "CANL", "3": "GND"}, "PESD2CAN", "CAN bus ESD protection")


# ---------------------------------------------------------------- sensor inputs
def sensor(name, adc, rpu=None, rs=None, rd=None, c=None):
    sig = name + "_IN"
    if rpu:        # fixed pull-up for an NTC thermistor / switch to ground
        R(rpu, "2.49k", "+5V_SENS", sig, fp=R1206, mpn="1% 0805")   # 1206: survives a wire shorted to 24 V
    R(rs, "10k", sig, adc, mpn="1% 0805")
    R(rd, "18k", adc, "GND", mpn="1% 0805")
    C(c, "100nF", adc, "GND")


sensor("IAT1", "IAT1_ADC", "R2", "R3", "R4", "C8")
sensor("IAT2", "IAT2_ADC", "R5", "R6", "R7", "C9")
sensor("PRESS", "PRESS_ADC", None, "R8", "R9", "C10")
sensor("LEVEL", "LEVEL_SIG", "R10", "R11", "R12", "C11")      # a switch: read as a digital input on D6
# sensor-rail monitor: the rail is about 4.7 V (5 V minus D9), so measure it and scale the sensors by it
R("R13", "10k", "+5V_SENS", "VSENS_ADC", mpn="1% 0805")
R("R14", "18k", "VSENS_ADC", "GND", mpn="1% 0805")
C("C12", "100nF", "VSENS_ADC", "GND")
# battery voltage monitor, tapped after the polyfuse so the sense trace is protected: 100k / 15k
R("R20", "100k", "VFUSE", "VBAT_ADC", mpn="1% 0805")
R("R21", "15k", "VBAT_ADC", "GND", mpn="1% 0805")
C("C17", "100nF", "VBAT_ADC", "GND")

# ---------------------------------------------------------------- pump driver
R("R17", "4.7k", "PUMP_PWM", "GND")
part("U3", "Driver_FET:FAN3111C", "UCC27517A", "Package_TO_SOT_SMD:SOT-23-5",
     {"1": "VDRV", "2": "GND", "3": "PUMP_PWM", "4": "GND", "5": "GATE_DRV"},
     "UCC27517ADBVR", "Low-side MOSFET gate driver, non-inverting (IN- tied to GND)")
R("R16", "680R", "VIN", "VDRV", fp=R1206)      # 1206 (0.25 W): 0.11 W at a 24 V jump start was 95 % of an 0805
part("D6", "Device:D_Zener", "15V", "Diode_SMD:D_SOD-123", {"1": "VDRV", "2": "GND"},
     "BZT52C15", "Keeps the gate-driver supply under 18 V")
C("C14", "1uF 50V", "VDRV", "GND")
R("R18", "10R", "GATE_DRV", "GATE")
R("R19", "10k", "GATE", "GND")
part("Q1", "Transistor_FET:Q_NMOS_GDS", "IPD025N06N", "Package_TO_SOT_SMD:TO-252-2",
     {"1": "GATE", "2": "PUMP_SW", "3": "GND"}, "IPD025N06N", "Pump low-side switch, 60 V 2.5 mohm")
part("D7", "Device:D_Schottky_AKA", "STPS1045B", "Package_TO_SOT_SMD:TO-252-2",
     {"1": "PUMP_SW", "2": "VBAT", "3": "PUMP_SW"}, "STPS1045B-TR", "Pump freewheel diode, 45 V 10 A")
# motor current sense: 5 mohm shunt in the pump return, inside the freewheel loop, x20 -> 0.1 V/A
part("R22", "Device:R", "5mR 3W", "Resistor_SMD:R_2512_6332Metric", {"1": "PUMP_N", "2": "PUMP_SW"},
     "WSLP25125L000FEA", "Pump current shunt")
part("U5", "Amplifier_Current:INA240A1D", "INA240A1", "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm",
     {"1": "PUMP_SW", "2": "GND", "3": "GND", "4": "GND", "5": "ISENSE_OUT", "6": "+3V3", "7": "GND", "8": "PUMP_N"},
     "INA240A1QDRQ1", "PWM-rejecting current-sense amplifier, gain 20")
C("C18", "100nF", "+3V3", "GND")
R("R23", "1k", "ISENSE_OUT", "ISENSE_ADC")
C("C19", "100nF", "ISENSE_ADC", "GND")

# ---------------------------------------------------------------- solenoid valve driver (12 V, 2 A max)
# Same arrangement as the pump: non-inverting driver, pull-down on the input, so the valve is OFF whenever
# the controller is unpowered, in reset or booting.  Drive D5 HIGH to open the valve.
R("R24", "4.7k", "SOL_CTRL", "GND")
part("U6", "Driver_FET:FAN3111C", "UCC27517A", "Package_TO_SOT_SMD:SOT-23-5",
     {"1": "VDRV", "2": "GND", "3": "SOL_CTRL", "4": "GND", "5": "SOL_GDRV"},
     "UCC27517ADBVR", "Low-side gate driver for the solenoid MOSFET (IN- tied to GND)")
C("C21", "1uF 50V", "VDRV", "GND")   # datasheet: 1 uF local bypass at the driver
R("R25", "10R", "SOL_GDRV", "SOL_GATE")
R("R26", "10k", "SOL_GATE", "GND")
part("Q2", "Transistor_FET:Q_NMOS_GDS", "IPD025N06N", "Package_TO_SOT_SMD:TO-252-2",
     {"1": "SOL_GATE", "2": "SOL_N", "3": "GND"}, "IPD025N06N", "Solenoid low-side switch (same part as Q1)")
part("D10", "Device:D_Schottky", "B360A", "Diode_SMD:D_SMA", {"1": "VBAT", "2": "SOL_N"},
     "SS36", "Solenoid flyback diode, 60 V 3 A")

# ---------------------------------------------------------------- schematic pages
# rows of references; "#NET" places a PWR_FLAG on that net (ERC helper)
PINOUT_TEXT = "MAIN CONNECTOR J1  (TE AMPSEAL 14-way)   row 1 = pins 1-5, row 2 = pins 6-9, row 3 = pins 10-14\n" + \
    "\n".join("%2d   %s" % (n, J1_FUNCTION[str(n)]) for n in range(1, 15))

SHEETS = [
    dict(name="Connector and Battery Input", file="connector.kicad_sch", paper="A4",
         title="MAIN CONNECTOR, MAIN FUSE, LOAD-DUMP CLAMP",
         notes=["Q3 blocks a reversed battery.  F3 (15 A mini blade fuse) protects the pump wiring and the board.\n"
                "D8 clamps load dump.  Pump + and solenoid + are taken from the fused rail VBAT.  Rated for a 10 A pump."],
         rows=[["J1", "Q3", "D11", "R27", "F3", "D8", "C15", "C24", "C22", "C23", "#GND", "#VBAT_IN"], ["H1", "H2", "H3", "H4"]]),
    dict(name="5V Supply", file="power.kicad_sch", paper="A4",
         title="LOGIC SUPPLY: PROTECTION AND 12 V TO 5 V BUCK",
         notes=["AP63205 (fixed 5 V): datasheet values L 4.7 uH, CIN 10 uF, COUT 2 x 22 uF, 100 nF bootstrap.\n"
                "VIN is limited by F1 + D1 to stay below the regulator's 35 V absolute maximum."],
         rows=[["F1", "D2", "D1", "C1", "C2", "U1", "C3", "L1", "C4", "C5", "#VIN", "#+5V"],
               ["D3", "C6", "R1", "D4", "F2", "D9", "C7"]]),
    dict(name="Controller and CAN", file="mcu.kicad_sch", paper="A4",
         title="XIAO ESP32-S3 AND CAN BUS",
         notes=["D0 IAT1   D1 IAT2   D2 12V sense   D3 pressure   D4 5V sense   D5 solenoid   D6 level\n"
                "D7 pump PWM   D8 pump current   D9 CAN TX   D10 CAN RX        Fit jumper JP4 to terminate the CAN bus."],
         rows=[["U4", "U2", "C13", "C16", "#+3V3"], ["R15", "JP4", "D5"]]),
    dict(name="Sensor Inputs", file="sensors.kicad_sch", paper="A4",
         title="SENSOR INPUTS AND SUPPLY MONITORS",
         notes=["Every 0-5 V input is divided x0.643 (10k / 18k) to fit the 3.3 V ADC.  IAT 1, IAT 2 and tank level have a\n"
                "fixed 2.49k pull-up to 5 V (NTC thermistors, level switch to ground).  12 V monitor = VBAT x 0.1304."],
         rows=[["R2", "R3", "R4", "C8", "R5", "R6", "R7", "C9"],
               ["R8", "R9", "C10", "R10", "R11", "R12", "C11"],
               ["R20", "R21", "C17", "R13", "R14", "C12"]]),
    dict(name="Pump Driver", file="pump.kicad_sch", paper="A4",
         title="PUMP DRIVER: LOW-SIDE PWM MOSFET, GATE DRIVER, CURRENT SENSE",
         notes=["Q1 needs ~10 V on the gate, so the UCC27517A driver runs from the battery rail (R16 + D6 clamp it to 15 V).\n"
                "R22 (5 mohm) sits inside the freewheel loop, so U5 reads true motor current: 0.1 V per amp."],
         rows=[["R17", "U3", "R16", "D6", "C14", "#VDRV", "R18", "R19", "Q1"],
               ["D7", "R22", "U5", "C18", "R23", "C19"]]),
    dict(name="Solenoid Driver", file="solenoid.kicad_sch", paper="A4",
         title="SOLENOID VALVE DRIVER: 12 V, 2 A, LOW-SIDE MOSFET WITH FLYBACK DIODE",
         notes=["Drive D5 HIGH to open the valve.  Low or floating (unpowered, reset, boot) = valve off.\n"
                "Solenoid + shares the fused 12 V output with the pump +."],
         rows=[["R24", "U6", "C21", "R25", "R26", "Q2", "D10"]]),
]


# ---------------------------------------------------------------- orderable part numbers (parts_catalog.py)
import parts_catalog as _cat
for _p in PARTS:
    _note = _p["mpn"] if _p["mpn"] and _p["mpn"] != _cat.lookup(_p)[1] else ""
    _p["mfr"], _p["mpn"] = _cat.lookup(_p)
    if _note and not _p["desc"] and _note != "1% 0805":
        _p["desc"] = _note


def nets():
    """net name -> list of (ref, pin)"""
    out = {}
    for p in PARTS:
        for pin, net in p["pins"].items():
            if net:
                out.setdefault(net, []).append((p["ref"], pin))
    return out


def sheet_of(ref):
    for i, s in enumerate(SHEETS):
        if any(ref in row for row in s["rows"]):
            return i
    raise KeyError(ref)


if __name__ == "__main__":
    n = nets()
    for k in sorted(n):
        print("%-10s %s" % (k, " ".join("%s.%s" % x for x in n[k])))
    print(len(PARTS), "parts", len(n), "nets")
    for k, v in n.items():
        if len(v) < 2:
            print("SINGLE-PIN NET", k, v)
    placed = [r for s in SHEETS for row in s["rows"] for r in row if not r.startswith("#")]
    print("unplaced:", [p["ref"] for p in PARTS if p["ref"] not in placed], "dupes:", len(placed) - len(set(placed)))
