"""Equivalent 100 kHz ripple current for one bulk capacitor, from the LTspice .four harmonics of I(C15).
Each harmonic is divided by Panasonic's ZA frequency correction factor (47-150 uF column) and the results
are added as squares (heating adds), then compared with the 2.0 A rms rating at 100 kHz / 105 C."""
import re, sys, math
K = [(100, 0.15), (200, 0.25), (300, 0.25), (500, 0.30), (1e3, 0.45), (2e3, 0.50), (3e3, 0.60), (5e3, 0.65),
     (10e3, 0.75), (15e3, 0.80), (20e3, 0.85), (30e3, 0.85), (40e3, 0.85), (50e3, 0.90), (100e3, 1.0)]
def k(f):
    c = K[0][1]
    for f0, v in K:
        if f >= f0: c = v
    return c
for name in sys.argv[1:]:
    t = open(name, encoding="latin1").read()
    rows = re.findall(r"^\s*(\d+)\s+([0-9.e+-]+)\s+([0-9.e+-]+)", t.split("Fourier components")[1], re.M)
    raw = sum((float(a) / math.sqrt(2)) ** 2 for _, f, a in rows)
    eq = sum((float(a) / math.sqrt(2) / k(float(f))) ** 2 for _, f, a in rows)
    print("%-10s rms (40 harmonics) %.2f A   equivalent at 100 kHz %.2f A   rating 2.00 A   -> %s"
          % (name, math.sqrt(raw), math.sqrt(eq), "OK" if math.sqrt(eq) <= 2.0 else "OVER"))
