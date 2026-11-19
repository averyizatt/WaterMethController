# Bring-up checklist - WaterMethController

Work down the list; stop at the first thing that is wrong. Tools: multimeter, bench supply with a current limit, a 12 V lamp or a 10-20 ohm power resistor as a dummy load. Keep the pump and valve unplugged until step 6.

## 1. Before power (board out of the car)

- [ ] Inspect every joint, especially the fine-pitch ICs and the XIAO castellations (no bridges).
- [ ] Check the orientation of each polarised part against the assembly drawing (`outputs/assembly-drawing.pdf`): Q3, D11, D8, C15, C24, D2, D1, U1, D3, D4, D9, U4, U2, D5, U3, D6, Q1, D7, U5, U6, Q2, D10.
- [ ] Resistance from each rail to GND (meter on ohms, black lead on GND). A reading under ~50 ohm is a short - find it before powering. Big capacitors make the reading climb for a few seconds; that is normal.

  - [ ] +5V_SENS to GND: ______ ohm
  - [ ] VBAT to GND: ______ ohm
  - [ ] VIN to GND: ______ ohm
  - [ ] +5V to GND: ______ ohm
  - [ ] +5V_MCU to GND: ______ ohm
  - [ ] +5V_SF to GND: ______ ohm
  - [ ] +3V3 to GND: ______ ohm
  - [ ] VDRV to GND: ______ ohm

## 2. Reverse polarity (no XIAO plugged into USB)

- [ ] Bench supply 13.8 V, current limit 100 mA, connected BACKWARDS to the battery input.
- [ ] Current should be ~0 mA and every rail ~0 V. If it current-limits, switch off at once.

## 3. First power

- [ ] Supply 13.8 V the right way round, current limit 100 mA, nothing else connected.
- [ ] Idle current: ______ mA (expect tens of mA; a current-limited supply means a fault).

| Rail | Expected | Measured |
|---|---|---|
| +5V_SENS | 4.70 V | |
| VBAT | 13.80 V | |
| VIN | 13.40 V | |
| +5V | 5.00 V | |
| +5V_MCU | 4.70 V | |
| +5V_SF | 5.00 V | |
| +3V3 | 3.30 V | |
| VDRV | 11.50 V | |

## 4. Controller

- [ ] Raise the current limit to 500 mA. Plug the XIAO's USB into the PC as well (the board 5 V and USB can be connected together - the Schottky stops back-feed).
- [ ] Flash `firmware/bringup/bringup.ino` (Arduino IDE, board: XIAO_ESP32S3). Open the serial monitor at 115200: it prints every input once a second.

## 5. Inputs (compare the serial monitor with these)

| Input | Apply on the wire | Pin should read |
|---|---|---|
| IAT1_ADC | open (nothing connected) | 3.21 V (pull-up 2490 ohm) |
| IAT1_ADC | shorted to GND | 0.00 V |
| IAT2_ADC | open (nothing connected) | 3.21 V (pull-up 2490 ohm) |
| IAT2_ADC | shorted to GND | 0.00 V |
| VBAT_ADC | 12.0 V | 1.565 V |
| VBAT_ADC | 13.8 V | 1.800 V |
| PRESS_ADC | 1.0 V | 0.643 V |
| PRESS_ADC | 2.5 V | 1.607 V |
| PRESS_ADC | 5.0 V | 3.214 V |
| VSENS_ADC | 1.0 V | 0.643 V |
| VSENS_ADC | 2.5 V | 1.607 V |
| VSENS_ADC | 5.0 V | 3.214 V |
| LEVEL_SIG | open (nothing connected) | 3.21 V (pull-up 2490 ohm) |
| LEVEL_SIG | shorted to GND | 0.00 V |
| ISENSE_ADC | (no load) | ~0.00 V = 0 A |

## 6. Outputs

- [ ] With a lamp / power resistor as the load and the supply limited to 2 A, type `on NAME`, then `off NAME` in the serial monitor for each output; for PWM outputs try `pwm NAME 20`, then 50, 80.
- [ ] Check the current-sense reading against the bench supply's current meter.
- [ ] Feel the MOSFETs, diodes and the regulator after a minute at full load (warm is fine, too hot to touch is not).
- [ ] Only then connect the real pump and valve, still on the bench supply.

## 7. In the car

- [ ] Fuse fitted, harness checked against `outputs/harness.md` before plugging in.
- [ ] Engine off, ignition on: rails and inputs as above. Then engine running: check the battery reading (13.5-14.5 V) and that nothing resets when the engine cranks.
