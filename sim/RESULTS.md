# LTspice results (rev C)

**Applied after these runs: R16 is now 680 ohm, D1 is now SMBJ24A, and (rev D) there are two 100 uF
bulk capacitors with pump PWM limited to 1 kHz. The single-capacitor table below is rev C and was judged
against the wrong (100 kHz) rating - see the README for the corrected analysis.** The full write-up with the
hand calculations is in the project README under "Simulation".

Run with `sh run_all.sh` (LTspice 26 batch mode); each `.cir` has a `.txt` with the raw measurements.

**Limits of these simulations:** the MOSFET, diode, TVS and zener models in `models.lib` are generic models
fitted to datasheet headline numbers, not manufacturer models. The MCP1416 is two switches, the INA240 an
ideal gain of 20. The pump is assumed to be 1.1 ohm + 500 uH, the harness 40 mohm + 3 uH, the valve
6.9 ohm + 30 mH. The AP63205 buck regulator is not simulated (no model). Heating is not simulated.

## Pump driver, 13.8 V, 80 % duty, about 9.5 A (`pump.cir`, `pump_lowf.cir`, `pump_2cap.cir`)

| | 500 Hz | 1 kHz | 5 kHz | 20 kHz |
|---|---|---|---|---|
| Motor current ripple (p-p) | - | 4.1 A | 0.87 A | 0.22 A |
| Q1 loss | - | 0.20 W | 0.19 W | 0.25 W |
| D7 freewheel diode loss | - | 0.87 W | 0.93 W | 0.94 W |
| R22 shunt loss | - | 0.46 W | 0.44 W | 0.46 W |
| Q3 reverse-protection loss | - | 0.36 W | 0.37 W | 0.28 W |
| **C15 ripple current (rms)** | 1.1 A | 1.7 A | **4.6 A** | **3.6 A** |
| VBAT ripple at the board (p-p) | 2.0 V | 2.4 V | 2.8 V | 0.9 V |
| Q1 drain peak | - | 32 V | 31 V | 31 V |
| Gate voltage | - | 13.7 V | 13.9 V | 13.0 V |
| Current-sense reading (0.1 V/A) | - | 0.949 V for 9.49 A | 0.942 V for 9.42 A | 0.958 V for 9.58 A |
| Current-sense ripple at the ADC (p-p) | 0.61 V | 0.29 V | 0.02 V | 0.001 V |

- Switching, losses and the 60 V rating are all comfortable; the drain turns off in about 25 ns.
- The current-sense output tracks the real average current to better than 0.1 %.
- **C15 ripple current is the weak point.** The capacitor is rated for roughly 2 A rms (check the EEHZA1H101P
  datasheet). At 1 kHz and below the battery carries most of the ripple and C15 is inside that; at 5-20 kHz
  C15 carries 3.6-4.6 A. 5 kHz is worst because the harness inductance resonates with the capacitor near
  9 kHz. Two 100 uF capacitors in parallel share 3.7 A at 20 kHz (about 1.85 A each) and 4.5 A at 5 kHz.
- At 1 kHz and below, average the current-sense reading over whole PWM periods in firmware.

## Solenoid output (`solenoid.cir`)

2.0 A on, Q2 loss 10 mW. At turn-off SOL_N is clamped 0.45 V above the battery (14.2 V), diode peak 2.0 A,
3 mJ per switch-off, current below 10 % after 9 ms. Works; the valve will release about 10 ms late, which is
the normal cost of a plain flyback diode.

## Reverse battery (`reverse.cir`)

At -14 V the board rail stays at 0 V and no current flows (Q3 blocks the full 14 V). Connected correctly, Q3
gate-source is clamped to -9.9 V and it drops 13 mV at 2.7 A.

## Sensor input (`sensor.cir`)

Ratio 0.6429 (5 V gives 3.214 V), 90 % settling in 1.5 ms. A sensor wire shorted to +14 V puts 0.78 mA into
the ESP32 pin clamp and -14 V puts 1.3 mA; both are within what the pin survives.

## Gate-driver supply (`vdrv.cir`, `vdrv_680.cir`)

| Supply | R16 = 100 ohm (as designed) | R16 = 680 ohm |
|---|---|---|
| 9 V | VDRV 8.5 V | 6.7 V (3 mA load assumed, i.e. 20 kHz PWM) |
| 13.8 V | 13.2 V | 11.5 V |
| 16 V | 15.0 V, zener 0.06 W | 13.7 V |
| **24 V (jump start)** | **zener D6 1.2 W, R16 0.67 W** | zener 0.15 W, R16 0.11 W |

**Problem:** D6 is a 0.4 W part and R16 an 0805 (0.125 W). A 24 V jump start held for a minute would
overheat both. 680 ohm fixes it; the cost is a lower gate voltage when cranking with high-frequency PWM.

## Load dump (`dump.cir`, `dump_fix.cir`)

| | Suppressed, 35 V / 1 ohm | Unsuppressed, 101 V / 2 ohm |
|---|---|---|
| VBAT peak | 29.0 V | 34.7 V |
| VIN peak (AP63205 limit 32 V) | 27.2 V | 30.1 V |
| D8 SMCJ24A | 68 W peak, 1.0 J | 783 W peak, 30 J |
| D1 SMBJ22A | 65 W peak, 2.2 J | 224 W peak, 12 J |
| D6 zener | 1.8 W peak | 2.2 W peak |

- **Suppressed dump (any car with a clamped alternator):** voltages are safe, but the small TVS D1 breaks down
  before the big one (25.6 V against 28.1 V) and takes more energy than D8. 65 W for about 100 ms is at or
  beyond what an SMB part is rated for. With D1 changed to SMBJ24A, D1 drops to 17 W / 0.3 J and D8 takes
  113 W / 2.5 J, with VIN at 28.7 V. The polyfuse F1 (modelled as a fixed 0.5 ohm) would also help in reality.
- **Unsuppressed dump:** the board does not survive this. D8 would have to absorb about 30 J, far beyond an
  SMC TVS. That needs a dedicated load-dump TVS (SM8S class) and is only a concern on vehicles without a
  clamped alternator.
