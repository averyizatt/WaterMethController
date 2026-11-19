"""WaterMethController rev D checks for pcbkit:  python scripts/sim.py   ->  sim/RESULTS-auto.md

Values are the rev D board (R16 680 ohm, UCC27517A drivers, two 100 uF bulk caps, PWM 1 kHz max).
The hand-written runs and their write-up are the other .cir files and RESULTS.md in this folder.
"""
SIMS = [
    dict(name="load_dump", bench="supply_transient",
         limits={"VIN_pk": (None, 35),           # AP63205 absolute max 35 V DC
                 "VZRAIL_pk": (None, 20)},       # UCC27517A VDD absolute max 20 V
         note="Suppressed (35 V) and unsuppressed ISO 16750-2 test A (101 V) load dump."),
    dict(name="reverse_battery", bench="reverse_battery",
         note="Battery reversed (-14 V, step 1), then connected correctly (step 2). VBAT must not go negative."),
    dict(name="pressure_input", bench="sensor_input",
         note="0.5-4.5 V sensor through 10k / 18k / 100 nF, plus shorts to +14 V and -14 V."),
    dict(name="level_input", bench="sensor_input", params=dict(PULLUP="2.49k", VLIST="0 5 14 -14"),
         note="Tank level switch input with the 2.49k pull-up to the sensor 5 V (0 = switch closed)."),
    dict(name="solenoid", bench="lowside_solenoid",
         note="2 A valve, UCC27517A driver, B360A flyback."),
    dict(name="gate_supply", bench="zener_rail",
         limits={"VRAIL": (6.0, 18.0)},          # UCC27517A works from 4.5 V; recommended max 18 V
         note="R16 680 ohm + 15 V zener from 9 V (cranking) to 24 V (jump start)."),
    dict(name="pump", bench="lowside_pwm",
         limits={"I_CBULK_rms": (None, 2.0)},    # EEHZA1H101P ripple rating, about 2 A rms each
         note="10 A pump at 80 % duty, 250 Hz - 1 kHz."),
]
