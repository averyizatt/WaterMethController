"""What each net really does - used by ratings.py, thermal.py, trackcheck.py, bringup.py, harness.py and firmware.py.

Voltages: (min, max) in volts relative to GND.  NET_VOLTAGE = steady worst case including a 24 V jump start and
sensor wires shorted to the battery; NET_TRANSIENT = short peaks from the sims (sim/RESULTS-auto.md load_dump,
unsuppressed case).  Currents: steady worst case in amps, for track widths, wire gauges and heat.
"""
AMBIENT = 85.0            # degC: engine bay, board in a closed box
COPPER_OZ = 2.0           # order 2 oz copper (README)

_IN = (-14.0, 24.0)       # sensor / bus wire that may be shorted to the battery (either way round)
NET_VOLTAGE = {
    "VBAT_IN": (-14.0, 24.0), "VBAT_Q": (0.0, 24.0), "VBAT": (0.0, 24.0), "VFUSE": (0.0, 24.0), "VIN": (0.0, 24.0),
    "RP_GATE": (0.0, 24.0), "SW": (-0.7, 24.0), "BST": (0.0, 29.0), "VDRV": (0.0, 15.1),
    "GATE_DRV": (0.0, 15.1), "GATE": (0.0, 15.1), "SOL_GDRV": (0.0, 15.1), "SOL_GATE": (0.0, 15.1),
    "PUMP_N": (0.0, 24.5), "PUMP_SW": (0.0, 24.5), "SOL_N": (0.0, 24.5),
    "+5V": (0.0, 5.25), "+5V_MCU": (0.0, 5.25), "+5V_SF": (0.0, 5.25), "+5V_SENS": (0.0, 5.25), "LED_A": (0.0, 5.25),
    "+3V3": (0.0, 3.4),
    "IAT1_IN": _IN, "IAT2_IN": _IN, "PRESS_IN": _IN, "LEVEL_IN": _IN, "CANH": _IN, "CANL": _IN, "CAN_TERM": _IN,
    # ADC / logic pins: held inside the ESP32's clamp diodes by the series resistors (sims: <1 mA clamp current)
    "IAT1_ADC": (-0.3, 3.6), "IAT2_ADC": (-0.3, 3.6), "PRESS_ADC": (-0.3, 3.6), "LEVEL_SIG": (-0.3, 3.6),
    "VBAT_ADC": (0.0, 3.6), "VSENS_ADC": (0.0, 3.4), "ISENSE_OUT": (0.0, 3.4), "ISENSE_ADC": (0.0, 3.4),
    "PUMP_PWM": (0.0, 3.4), "SOL_CTRL": (0.0, 3.4), "CAN_TX": (0.0, 3.4), "CAN_RX": (0.0, 3.4),
}
NET_TRANSIENT = {   # unsuppressed ISO 16750-2 load dump (sim: VBAT 35.2 V, VIN 32.0 V, VDRV 15.2 V)
    "VBAT_IN": (-14.0, 36.0), "VBAT_Q": (0.0, 35.5), "VBAT": (0.0, 35.3), "VFUSE": (0.0, 35.3), "VIN": (0.0, 32.0),
    "SW": (-1.0, 32.0), "BST": (0.0, 37.0), "PUMP_N": (0.0, 35.8), "PUMP_SW": (0.0, 35.8), "SOL_N": (0.0, 35.8),
    "VDRV": (0.0, 15.2), "GATE_DRV": (0.0, 15.2), "GATE": (0.0, 15.2), "SOL_GDRV": (0.0, 15.2), "SOL_GATE": (0.0, 15.2),
    "RP_GATE": (0.0, 35.3),
}
NET_DIFF = {        # nets that move together: V(A) - V(B)
    ("BST", "SW"): (0.0, 5.5),                 # bootstrap cap holds BST ~5 V above SW
    ("RP_GATE", "VBAT_Q"): (-10.5, 0.7),       # Q3 gate clamped by D11 (10 V zener); sim -9.997 V
    ("VBAT_IN", "VBAT_Q"): (-14.0, 0.5),       # Q3 off with a reversed battery (blocks 14 V), ~25 mV drop when on
    ("VIN", "VDRV"): (0.0, 9.0),               # R16: 24 V jump start - 15 V zener (sim P_R16 0.109 W)
    ("GATE_DRV", "GATE"): (-0.5, 0.5), ("SOL_GDRV", "SOL_GATE"): (-0.5, 0.5),   # gate resistors: only edge pulses
    ("CANH", "CAN_TERM"): (-3.0, 3.0),         # termination: normal bus levels (a bus wire shorted to 24 V would
                                               # put 24 V across the 120R - it would burn, like on any CAN node)
}
NET_CURRENT = {     # amps, steady worst case
    "VBAT_IN": 12.5, "VBAT_Q": 12.5, "VBAT": 12.5, "PUMP_N": 10.0, "PUMP_SW": 10.0, "SOL_N": 2.0,
    "VFUSE": 0.5, "VIN": 0.5, "SW": 2.0, "+5V": 1.0, "+5V_MCU": 0.5, "+5V_SENS": 0.2, "+5V_SF": 0.2, "+3V3": 0.2,
    "GND": 12.5,
}
# heat in parts the sims do not cover (W): buck regulator at ~0.5 A out, 88 % efficient
POWER = {"U1": 0.35}
# heat from the sims (sim/out/<name>.txt): (sim name, measurement) -> ref; the worst step is used
SIM_POWER = {("pump", "P_Q"): "Q1", ("pump", "P_DFW"): "D7", ("pump", "P_SHUNT"): "R22", ("pump", "P_QREV"): "Q3",
             ("solenoid", "P_Q_on"): "Q2", ("gate_supply", "P_Z"): "D6", ("gate_supply", "P_RZ"): "R16"}
# expected rail voltages at 13.8 V in (bring-up checklist): D3 / D9 Schottky drops, sim gate_supply step 2
SUPPLY_V = 13.8
NOMINAL = {"VBAT": 13.8, "VIN": 13.4, "+5V": 5.0, "+5V_MCU": 4.7, "+5V_SENS": 4.7, "+5V_SF": 5.0, "+3V3": 3.3, "VDRV": 11.5}
# harness: pin 5 is the power ground (pump return), pin 14 only the sensor ground
PIN_CURRENT = {"J1": {"5": 12.5, "14": 0.3}}
# AMPSEAL gold contacts 770520-3: 20-16 AWG wire (check the TE drawing for your exact contact)
CONTACT_MAX = {"J1": (16, "AMPSEAL 770520 contacts")}
# enclosure: the vertical AMPSEAL stands ~22 mm tall and its flange overhangs the bottom edge (panel mount)
ENCLOSURE = {"height": 28.0, "cutouts": {"J1": {"z": [0, 24]}, "U4": {"z": [0, 6]}}}
