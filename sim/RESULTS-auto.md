# Simulation results - WaterMethController

Run 2026-11-18 21:12 with `python scripts/sim.py` (LTspice batch mode). Part models are generic fits to datasheet numbers unless the project's sim/models.lib has manufacturer models. Each check's netlist and full log are in sim/out/.
**All limits met.**


## load_dump

Suppressed (35 V) and unsuppressed ISO 16750-2 test A (101 V) load dump.

Bench `supply_transient`, default values. 2.1 s.

| Measurement | case=1 | case=2 | Limit | Result |
|---|---|---|---|---|
| vbat_pk | 29.38 | 35.23 |  |  |
| vin_pk | 28.69 | 31.99 |  .. 35 | PASS |
| i_tvs1_pk | 3.809 | 24.54 |  |  |
| p_tvs1_pk | 111.9 | 864.8 |  |  |
| e_tvs1 | 2.436 | 35.87 |  |  |
| p_tvs2_pk | 17.55 | 167.5 |  |  |
| e_tvs2 | 309m | 6.72 |  |  |
| vzrail_pk | 15.12 | 15.15 |  .. 20 | PASS |
| p_z_pk | 272m | 345m |  |  |
| e_z | 26.3m | 41.8m |  |  |
| p_rz_pk | 271m | 417m |  |  |
| vgs_rev_min | -9.985 | -9.995 | -20 ..  | PASS |
| vadc_pk | 3.706 | 3.789 |  |  |
| i_clamp_pk | 6.03u | 35u |  .. 1m | PASS |

## reverse_battery

Battery reversed (-14 V, step 1), then connected correctly (step 2). VBAT must not go negative.

Bench `reverse_battery`, default values. 2.0 s.

| Measurement | vb=-14 | vb=13.8 | Limit | Result |
|---|---|---|---|---|
| vbat_end | -390p | 13.65 |  |  |
| vbat_min | -32.9u | 0 | -700m ..  | PASS |
| i_bat_end | -82.8p | 2.73 |  |  |
| i_bat_pk | 57.6u | 4.079 |  |  |
| vgs_rev | 490p | -9.935 |  |  |
| v_drop | -14 | 27.3m |  |  |

## pressure_input

0.5-4.5 V sensor through 10k / 18k / 100 nF, plus shorts to +14 V and -14 V.

Bench `sensor_input`, default values. 1.4 s.

| Measurement | vs=-14 | vs=0.5 | vs=2.5 | vs=4.5 | vs=5 | vs=14 | Limit | Result |
|---|---|---|---|---|---|---|---|---|
| v_adc | -719m | 321m | 1.607 | 2.893 | 3.214 | 3.971 |  |  |
| ratio | 51.4m | 643m | 643m | 643m | 643m | 284m |  |  |
| i_clamp_hi | -1n | -1n | -1n | -1n | -841p | 782u |  .. 2m | PASS |
| i_clamp_lo | 1.29m | -999p | -1n | -1n | -1n | -1n |  .. 2m | PASS |
| t_settle_90 | failed | 1.48m | 1.48m | 1.48m | 1.48m | 326u |  |  |

## level_input

Tank level switch input with the 2.49k pull-up to the sensor 5 V (0 = switch closed).

Bench `sensor_input`, PULLUP=2.49k, VLIST=0 5 14 -14. 1.4 s.

| Measurement | vs=-14 | vs=0 | vs=5 | vs=14 | Limit | Result |
|---|---|---|---|---|---|---|
| v_adc | -719m | 7.74u | 3.214 | 3.971 |  |  |
| ratio | 51.4m | 1e+200 | 643m | 284m |  |  |
| i_clamp_hi | -1n | -1n | -841p | 782u |  .. 2m | PASS |
| i_clamp_lo | 1.29m | -0.166p | -1n | -1n |  .. 2m | PASS |
| t_settle_90 | failed | failed | 1.48m | 326u |  |  |

## solenoid

2 A valve, UCC27517A driver, B360A flyback.

Bench `lowside_solenoid`, default values. 1.5 s.

| Measurement | value | Limit | Result |
|---|---|---|---|
| i_on | 1.984 |  |  |
| v_soln_max | 14.31 |  |  |
| v_over_bat | 512m |  .. 1.5 | PASS |
| i_dfly_pk | 1.985 |  |  |
| p_q_on | 10.1m |  |  |
| t_rise90 | 10.8m |  |  |
| t_fall10 | 50m |  |  |
| e_dfly | 3.34m |  |  |

## gate_supply

R16 680 ohm + 15 V zener from 9 V (cranking) to 24 V (jump start).

Bench `zener_rail`, default values. 1.2 s.

| Measurement | vb=9 | vb=13.8 | vb=16 | vb=24 | Limit | Result |
|---|---|---|---|---|---|---|
| vrail | 6.713 | 11.49 | 13.68 | 15.07 | 6 .. 18 | PASS |
| i_z | 1.01n | 1.01n | 1.01n | 9.68m |  |  |
| p_z | 6.76n | 11.6n | 13.9n | 146m |  |  |
| p_rz | 6.12m | 6.12m | 6.12m | 109m |  |  |

## pump

10 A pump at 80 % duty, 250 Hz - 1 kHz.

Bench `lowside_pwm`, default values. 15.6 s.

| Measurement | f=250 | f=500 | f=1000 | Limit | Result |
|---|---|---|---|---|---|
| i_motor_avg | 9.577 | 9.457 | 9.458 |  |  |
| i_motor_pp | 10.01 | 7.085 | 4.112 |  |  |
| p_q | 263m | 219m | 202m |  |  |
| p_dfw | 6.5m | 717m | 866m |  |  |
| p_shunt | 493m | 470m | 455m |  |  |
| p_qrev | 987m | 834m | 778m |  |  |
| i_cbulk_rms | 109m | 665m | 979m |  .. 2 | PASS |
| i_ccer_rms | 19.1m | 110m | 165m |  |  |
| vbat_pp | 657m | 1.424 | 1.603 |  |  |
| vbat_min | 13.14 | 13.14 | 12.92 |  |  |
| vds_max | 14.2 | 37.33 | 36.95 |  .. 48 | PASS |
| vgs_max | 12.37 | 12.1 | 11.96 |  .. 20 | PASS |
| vdrv_avg | 11.83 | 11.8 | 11.84 |  |  |
| isense_adc | 911m | 946m | 946m |  |  |
| isense_pp | 946m | 606m | 292m |  |  |
| t_off | failed | 17.4n | 17.3n |  |  |
| t_on | 8.42n | 10.1n | 10.6n |  |  |

