"""Draws the WaterMethController harness drawing (J1 pinout to every device) as outputs/harness-diagram.svg.

    python scripts/harness_diagram.py      # then render the .svg to .png in any browser (or Chrome headless)

Facts: pins, functions and gauges from outputs/harness.md and README.md; cavity positions from the footprint
WaterMeth.pretty/TE_AMPSEAL_776261_14P_Vertical.kicad_mod; IAT 1 (pin 10) is the air before the nozzle in the
firmware (DIYWaterMethInjection include/analog_inputs.h); the tank switch sense is set on the web page.
"""
from datetime import date
from pathlib import Path

W, H = 2400, 1720
CX0, CX1 = 40, 420          # J1 block
DX0, DX1 = 1260, 1660       # device boxes (terminals on DX0)
PX0, PX1 = 1710, 2360       # right-hand panel
INK, SUB, MUTE = '#1c1d1f', '#55595e', '#8b8e91'
out = []
add = out.append


def text(x, y, s, size=17, weight=600, fill=INK, anchor='start', mono=False):
    fam = ' font-family="Consolas, \'Cascadia Mono\', monospace"' if mono else ''
    add(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{fam}>{s}</text>')


COL = {'red': '#d42a2a', 'black': '#1c1d1f', 'yellow': '#e3b500', 'green': '#2f9a3a', 'orange': '#f07a10',
       'white': '#e9eaeb', 'blue': '#2a66d4', 'violet': '#8a3fc4', 'brown': '#8a5a2b', 'grey': '#8b8e91', 'pink': '#e05aa0'}

# pin, y, function, colour name ('*' = suggested)
PINS = [
    (4, 230, '+12 V battery in', 'red'),
    (9, 275, '+12 V battery in', 'red'),
    (5, 350, 'Ground in', 'black'),
    (2, 450, 'Pump − (switched)', 'white*'),
    (3, 515, 'Fused +12 V out', 'red'),
    (13, 600, 'Solenoid − (switched)', 'blue*'),
    (6, 700, 'CAN H', 'yellow'),
    (7, 745, 'CAN L', 'green'),
    (1, 845, 'Sensor +5 V', 'orange'),
    (12, 890, 'Pressure signal', 'violet*'),
    (10, 980, 'IAT 1 signal', 'brown*'),
    (11, 1070, 'IAT 2 signal', 'pink*'),
    (8, 1160, 'Tank level switch', 'grey*'),
    (14, 1260, 'Sensor ground', 'black'),
]
Y = {p: y for p, y, *_ in PINS}
C = {p: COL[c.rstrip('*')] for p, _, _, c in PINS}

# Cut list: id, from, to, gauge, colour, note
WIRES = [
    ('W01', 'J1-4', 'S1', '18', 'red', ''),
    ('W02', 'J1-9', 'S1', '18', 'red', ''),
    ('W03', 'S1', 'Fuse → battery +', '14', 'red', 'fuse near battery'),
    ('W04', 'J1-5', 'Battery − / chassis', '16', 'black', 'contact max 16 AWG'),
    ('W05', 'J1-2', 'Pump −', '16', 'white*', 'up to 10 A'),
    ('W06', 'J1-3', 'S2', '16', 'red', 'up to 12.5 A'),
    ('W07', 'S2', 'Pump +', '16', 'red', ''),
    ('W08', 'S2', 'Solenoid +', '22', 'red', ''),
    ('W09', 'J1-13', 'Solenoid −', '22', 'blue*', '2 A'),
    ('W10', 'J1-6', 'CAN H', '22', 'yellow', 'twist with W11'),
    ('W11', 'J1-7', 'CAN L', '22', 'green', 'twist with W10'),
    ('W12', 'J1-1', 'Pressure +5 V', '22', 'orange', ''),
    ('W13', 'J1-12', 'Pressure signal', '22', 'violet*', ''),
    ('W14', 'J1-10', 'IAT 1 (pre-injection)', '22', 'brown*', ''),
    ('W15', 'J1-11', 'IAT 2 (post-injection)', '22', 'pink*', ''),
    ('W16', 'J1-8', 'Tank level switch', '22', 'grey*', ''),
    ('W17', 'J1-14', 'S3', '22', 'black', ''),
    ('W18', 'S3', 'Pressure ground', '22', 'black', ''),
    ('W19', 'S3', 'IAT 1', '22', 'black', ''),
    ('W20', 'S3', 'IAT 2', '22', 'black', ''),
    ('W21', 'S3', 'Tank level switch', '22', 'black', ''),
]


def path(d, col, w):
    if col in (COL['black'],):
        add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/>')
    else:
        add(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 2.5}" stroke-linejoin="round"/>')
        add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/>')


def wire(pts, col, w=5, hops=()):
    d = f'M{pts[0][0]},{pts[0][1]}'
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if y0 == y1:
            for hx in sorted(h for h in hops if min(x0, x1) < h < max(x0, x1)):
                d += f' L{hx - 10},{y0} A10,10 0 0 1 {hx + 10},{y0}'
        d += f' L{x1},{y1}'
    path(d, col, w)


def badge(x, y, wid, gauge='', cname=''):
    add(f'<rect x="{x}" y="{y - 12}" width="50" height="24" rx="5" fill="{INK}"/>')
    text(x + 25, y + 6, wid, 14, 800, '#ffffff', 'middle', mono=True)
    if gauge:
        star = cname.endswith('*')
        text(x + 60, y - 10, f'{gauge} AWG {cname.rstrip("*")}' + (' †' if star else ''), 14, 700, SUB)


def splice(x, y, name):
    add(f'<circle cx="{x}" cy="{y}" r="9" fill="{INK}"/>')
    add(f'<rect x="{x - 17}" y="{y - 40}" width="34" height="20" rx="10" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    text(x, y - 25, name, 13, 800, INK, 'middle')


def device(y0, y1, title, sub, terms, glyph):
    add(f'<rect x="{DX0}" y="{y0}" width="{DX1 - DX0}" height="{y1 - y0}" rx="10" fill="#f4f5f6" stroke="{INK}" stroke-width="2.5"/>')
    ys = [t[0] for t in terms]
    gx0, gx1, gy0, gy1 = DX0 + 52, DX0 + 112, min(ys) - 14, max(ys) + 14
    for y, lab in terms:
        add(f'<line x1="{DX0}" y1="{y}" x2="{gx0}" y2="{y}" stroke="{INK}" stroke-width="3"/>')
        add(f'<circle cx="{DX0}" cy="{y}" r="8" fill="#fff" stroke="{INK}" stroke-width="3"/>')
        text(DX0 + 14, y - 6, lab, 13, 800, SUB)
    add(f'<rect x="{gx0}" y="{gy0}" width="{gx1 - gx0}" height="{gy1 - gy0}" rx="4" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
    glyph((gx0 + gx1) / 2, (gy0 + gy1) / 2, gy1 - gy0)
    text(DX0 + 130, y0 + 30, title, 19, 800)
    for i, line in enumerate(sub):
        text(DX0 + 130, y0 + 54 + i * 21, line, 14, 600, SUB)


# glyphs drawn inside the device symbol box, centred on (x, y), box height h
def g_battery(x, y, h):
    for i, (dy, ln, w) in enumerate([(-14, 34, 3), (-5, 18, 6), (5, 34, 3), (14, 18, 6)]):
        add(f'<line x1="{x - ln / 2}" y1="{y + dy}" x2="{x + ln / 2}" y2="{y + dy}" stroke="{INK}" stroke-width="{w}"/>')


def g_motor(x, y, h):
    add(f'<circle cx="{x}" cy="{y}" r="17" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
    text(x, y + 7, 'M', 19, 800, INK, 'middle')


def g_coil(x, y, h):
    n, r = 4, (h - 20) / 8
    d = f'M{x},{y - 4 * r}' + ''.join(f' a{r},{r} 0 0 1 0,{2 * r}' for _ in range(n))
    add(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="3"/>')
    add(f'<line x1="{x - 12}" y1="{y - 4 * r}" x2="{x - 12}" y2="{y + 4 * r}" stroke="{INK}" stroke-width="2"/>')


def g_can(x, y, h):
    add(f'<rect x="{x - 20}" y="{y - 13}" width="40" height="26" rx="4" fill="#26282b"/>')
    add(f'<path d="M{x - 13},{y + 5} l7,-10 l6,8 l7,-6 l6,4" fill="none" stroke="#f2a900" stroke-width="2.5"/>')


def g_press(x, y, h):
    add(f'<circle cx="{x}" cy="{y}" r="19" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
    text(x, y + 7, 'P', 19, 800, INK, 'middle')


def g_therm(x, y, h):
    add(f'<rect x="{x - 7}" y="{y - 13}" width="14" height="26" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
    add(f'<path d="M{x - 15},{y + 13} l8,0 l16,-26" fill="none" stroke="{INK}" stroke-width="2"/>')
    text(x + 18, y + 16, 't°', 11, 800, INK, 'middle')


def g_switch(x, y, h):
    add(f'<circle cx="{x - 12}" cy="{y + 8}" r="3.5" fill="{INK}"/><circle cx="{x + 12}" cy="{y + 8}" r="3.5" fill="{INK}"/>')
    add(f'<line x1="{x - 12}" y1="{y + 8}" x2="{x + 13}" y2="{y - 6}" stroke="{INK}" stroke-width="3"/>')
    add(f'<circle cx="{x}" cy="{y - 13}" r="6" fill="none" stroke="{INK}" stroke-width="2"/>')


# ================= page =================
add(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
add(f'<rect x="12" y="12" width="{W - 24}" height="{H - 24}" fill="none" stroke="{INK}" stroke-width="3"/>')
text(CX0, 74, 'WATER/METH CONTROLLER · WIRING HARNESS', 38, 800)
text(CX0, 108, 'Rev D board, connector J1 (TE AMPSEAL 14, header 1-776261-1). Every wire from the plug to the device it serves.', 18, 600, SUB)

# ---- J1 block ----
add(f'<rect x="{CX0}" y="160" width="{CX1 - CX0}" height="{1300 - 160}" rx="14" fill="#26282b"/>')
text((CX0 + CX1) / 2, 194, 'J1 · AMPSEAL 14 PLUG', 20, 800, '#f2a900', 'middle')
for p, y, fn, cname in PINS:
    add(f'<rect x="{CX0 + 14}" y="{y - 19}" width="{CX1 - CX0 - 28}" height="38" rx="6" fill="#3a3d41"/>')
    add(f'<circle cx="{CX0 + 40}" cy="{y}" r="16" fill="#f2a900"/>')
    text(CX0 + 40, y + 6, str(p), 17, 800, INK, 'middle')
    text(CX0 + 68, y + 6, fn, 17, 700, '#ffffff')
    add(f'<rect x="{CX1 - 24}" y="{y - 8}" width="24" height="16" fill="{C[p]}" stroke="#000" stroke-width="1.5"/>')
for y, cap in [(206 + 0, ''), (312, 'POWER'), (412, 'PUMP + VALVE'), (662, 'CAN'), (807, 'SENSORS')]:
    if cap:
        text(CX0 + 20, y + 6, cap, 13, 800, MUTE)
BX = CX1 + 18   # wire badges just outside the plug

# ---- power ----
device(195, 385, 'BATTERY', ['12 V battery; ground at the', 'battery − or a clean chassis point'],
       [(252, '+'), (350, '−')], g_battery)
wire([(CX1, Y[4]), (700, Y[4]), (700, 252)], C[4])
wire([(CX1, Y[9]), (700, Y[9]), (700, 252)], C[9])
wire([(700, 252), (DX0, 252)], COL['red'], 7)
splice(700, 252, 'S1')
fx = 1050
add(f'<rect x="{fx - 50}" y="235" width="100" height="34" rx="6" fill="#fff6d6" stroke="{INK}" stroke-width="2.5"/>')
add(f'<path d="M{fx - 32},252 c10,-14 22,-14 32,0 s22,14 32,0" fill="none" stroke="{INK}" stroke-width="2.5"/>')
text(fx, 292, '15 A blade fuse', 14, 800, INK, 'middle')
badge(780, 252, 'W03', '14', 'red')
wire([(CX1, Y[5]), (DX0, 350)], C[5], 6)
badge(BX, Y[4], 'W01', '18', 'red'); badge(BX, Y[9], 'W02', '18', 'red'); badge(BX, Y[5], 'W04', '16', 'black')

# ---- pump + valve ----
device(415, 495, 'PUMP', ['12 V, up to 10 A'], [(450, '−'), (480, '+')], g_motor)
device(510, 630, 'SOLENOID VALVE', ['12 V, 2 A max', 'Flyback diode is on the board'], [(560, '+'), (600, '−')], g_coil)
wire([(CX1, Y[2]), (DX0, 450)], C[2])
wire([(CX1, Y[3]), (800, Y[3])], C[3])
wire([(800, Y[3]), (800, 480), (DX0, 480)], C[3])
wire([(800, Y[3]), (800, 560), (DX0, 560)], C[3], 4)
splice(800, Y[3], 'S2')
wire([(CX1, Y[13]), (DX0, 600)], C[13], 4)
badge(BX, Y[2], 'W05', '16', 'white*'); badge(BX, Y[3], 'W06', '16', 'red'); badge(BX, Y[13], 'W09', '22', 'blue*')
badge(1000, 480, 'W07'); badge(1000, 560, 'W08')

# ---- CAN ----
device(660, 785, 'CAN BUS', ['Frogdash dash (Frogdash build)', 'Stand-alone: optional, for firmware', 'updates from a PC'],
       [(700, 'H'), (745, 'L')], g_can)
tx0, tx1, n = 760, 1180, 8
wire([(CX1, Y[6]), (tx0, Y[6])], C[6], 4)
wire([(CX1, Y[7]), (tx0, Y[7])], C[7], 4)
seg = (tx1 - tx0) / n
for i in range(n):
    xa, xb = tx0 + i * seg, tx0 + (i + 1) * seg
    ya, yb = (Y[6], Y[7]) if i % 2 == 0 else (Y[7], Y[6])
    for y0, y1, col in [(ya, yb, C[6]), (yb, ya, C[7])]:
        path(f'M{xa},{y0} C{xa + seg / 2},{y0} {xb - seg / 2},{y1} {xb},{y1}', col, 4)
wire([(tx1, Y[6]), (DX0, Y[6])], C[6], 4)
wire([(tx1, Y[7]), (DX0, Y[7])], C[7], 4)
text((tx0 + tx1) / 2, Y[7] + 36, 'twisted pair, about 1 twist per 25 mm · bus needs 120 Ω at each end', 14, 700, SUB, 'middle')
badge(BX, Y[6], 'W10', '22', 'yellow'); badge(BX, Y[7], 'W11', '22', 'green')

# ---- sensors ----
GB = 1160
device(815, 935, 'PRESSURE SENSOR', ['250 psi, 0.5–4.5 V, 3-wire', 'In the line after the pump'],
       [(845, '+5V'), (890, 'SIG'), (920, 'GND')], g_press)
device(955, 1030, 'IAT 1 · PRE-INJECTION', ['NTC thermistor, before the nozzle'], [(980, ''), (1010, '')], g_therm)
device(1045, 1120, 'IAT 2 · POST-INJECTION', ['NTC thermistor, after the nozzle'], [(1070, ''), (1100, '')], g_therm)
device(1135, 1210, 'TANK LEVEL SWITCH', ['Switches the signal to ground ‡'], [(1160, ''), (1190, '')], g_switch)
wire([(CX1, Y[1]), (DX0, 845)], C[1], 4)
wire([(CX1, Y[12]), (DX0, 890)], C[12], 4)
wire([(CX1, Y[10]), (DX0, 980)], C[10], 4, hops=[GB])
wire([(CX1, Y[11]), (DX0, 1070)], C[11], 4, hops=[GB])
wire([(CX1, Y[8]), (DX0, 1160)], C[8], 4, hops=[GB])
wire([(CX1, Y[14]), (GB, Y[14]), (GB, 920)], C[14], 4)
for y, wid in ((920, 'W18'), (1010, 'W19'), (1100, 'W20'), (1190, 'W21')):
    wire([(GB, y), (DX0, y)], C[14], 4)
    add(f'<circle cx="{GB}" cy="{y}" r="7" fill="{INK}"/>')
    add(f'<rect x="{GB + 22}" y="{y - 10}" width="44" height="20" rx="4" fill="{INK}"/>')
    text(GB + 44, y + 5, wid, 12, 800, '#fff', 'middle', mono=True)
add(f'<rect x="{GB - 17}" y="{Y[14] - 40}" width="34" height="20" rx="10" fill="#fff" stroke="{INK}" stroke-width="2"/>')
text(GB, Y[14] - 25, 'S3', 13, 800, INK, 'middle')
add(f'<circle cx="{GB}" cy="{Y[14]}" r="9" fill="{INK}"/>')
for p, wid, cn in ((1, 'W12', 'orange'), (12, 'W13', 'violet*'), (10, 'W14', 'brown*'), (11, 'W15', 'pink*'),
                   (8, 'W16', 'grey*'), (14, 'W17', 'black')):
    badge(BX, Y[p], wid, '22', cn)

# ================= right panel =================
# ---- cavity map ----
add(f'<rect x="{PX0}" y="160" width="{PX1 - PX0}" height="440" rx="12" fill="#f4f5f6" stroke="{INK}" stroke-width="2"/>')
text(PX0 + 24, 196, 'J1 CAVITY MAP', 20, 800)
text(PX0 + 24, 222, 'Plug seen from its wire side (= the header on the board seen from above)', 14, 600, SUB)
S = 22                      # px per mm
ox, oy = PX0 + (PX1 - PX0) / 2 - 8 * S, 305
add(f'<rect x="{ox - 2.8 * S}" y="{oy - 2.6 * S}" width="{21.6 * S}" height="{13.2 * S}" rx="22" fill="#26282b"/>')
add(f'<rect x="{ox + 8 * S - 60}" y="{oy - 2.6 * S - 14}" width="120" height="16" rx="4" fill="#26282b"/>')
text(ox + 8 * S + 72, oy - 2.6 * S - 2, '← KEYING RIB (pin 1 row)', 13, 800, SUB)
CAV = {1: (0, 0), 2: (4, 0), 3: (8, 0), 4: (12, 0), 5: (16, 0), 6: (2, 4), 7: (6, 4), 8: (10, 4), 9: (14, 4),
       10: (0, 8), 11: (4, 8), 12: (8, 8), 13: (12, 8), 14: (16, 8)}
for p, (mx, my) in CAV.items():
    cx, cy = ox + mx * S, oy + my * S
    add(f'<circle cx="{cx}" cy="{cy}" r="33" fill="{C[p]}" stroke="#000" stroke-width="3"/>')
    add(f'<circle cx="{cx}" cy="{cy}" r="21" fill="#ffffff"/>')
    text(cx, cy + 7, str(p), 19, 800, INK, 'middle')
text(PX0 + 24, 580, 'Ring colour = wire colour. Check the numbers moulded on the plug before inserting contacts.', 14, 600, SUB)

# ---- cut list ----
TY = 630
rows = len(WIRES)
RH = 30
add(f'<rect x="{PX0}" y="{TY}" width="{PX1 - PX0}" height="{60 + RH * rows + 30}" rx="12" fill="#ffffff" stroke="{INK}" stroke-width="2"/>')
text(PX0 + 24, TY + 34, 'WIRE CUT LIST', 20, 800)
cols = [PX0 + 24, PX0 + 92, PX0 + 168, PX0 + 384, PX0 + 438]
hy = TY + 62
for x, h in zip(cols, ['WIRE', 'FROM', 'TO', 'AWG', 'COLOUR / NOTE']):
    text(x, hy, h, 12, 800, MUTE)
for i, (wid, fr, to, g, cn, note) in enumerate(WIRES):
    y = hy + 12 + (i + 1) * RH - 8
    if i % 2 == 0:
        add(f'<rect x="{PX0 + 10}" y="{y - 20}" width="{PX1 - PX0 - 20}" height="{RH}" fill="#f4f5f6"/>')
    text(cols[0], y, wid, 14, 800, INK, mono=True)
    text(cols[1], y, fr, 14, 700)
    text(cols[2], y, to, 14, 600)
    text(cols[3], y, g, 14, 700)
    add(f'<rect x="{cols[4]}" y="{y - 13}" width="18" height="16" fill="{COL[cn.rstrip("*")]}" stroke="#000" stroke-width="1.2"/>')
    text(cols[4] + 26, y, cn.rstrip('*') + (' †' if cn.endswith('*') else '') + (f' · {note}' if note else ''), 13, 600, SUB)

# ---- notes ----
NY = TY + 60 + RH * rows + 58
notes = [
    'Pins 2, 3, 5 carry the pump current. AMPSEAL contacts take 16 AWG max: keep those runs short.',
    'Pin 14 (sensor ground) stays apart from pin 5 in the harness: the board joins them at one point.',
    'Route sensor and CAN wires away from the pump and valve wires.',
    'One IAT only: either pin 10 or 11; it reads as pre-injection.',
    '† Suggested colour: a free choice; label the wire.',
    '‡ Closes when low or when full: set it on the web page, Hardware tab, Tank switch.',
]
add(f'<rect x="{PX0}" y="{NY - 10}" width="{PX1 - PX0}" height="{30 + 26 * len(notes)}" rx="10" fill="#fff6d6" stroke="#d9b648" stroke-width="2"/>')
for i, n_ in enumerate(notes):
    text(PX0 + 20, NY + 18 + i * 26, ('' if n_[0] in '†‡' else '•  ') + n_, 14, 600, '#3a3d41')

# ---- title block ----
TB = H - 150
add(f'<rect x="{PX0}" y="{TB}" width="{PX1 - PX0}" height="120" fill="#ffffff" stroke="{INK}" stroke-width="2.5"/>')
add(f'<line x1="{PX0}" y1="{TB + 60}" x2="{PX1}" y2="{TB + 60}" stroke="{INK}" stroke-width="1.5"/>')
for x in (PX0 + 260, PX0 + 430):
    add(f'<line x1="{x}" y1="{TB + 60}" x2="{x}" y2="{TB + 120}" stroke="{INK}" stroke-width="1.5"/>')
text(PX0 + 16, TB + 25, 'TITLE', 11, 800, MUTE)
text(PX0 + 16, TB + 50, 'WaterMethController · J1 wiring harness', 20, 800)
for x, lab, val in ((PX0 + 16, 'DRAWING', 'WMC-HAR-01'), (PX0 + 276, 'BOARD', 'Rev D'), (PX0 + 446, 'DATE · SHEET', f'{date.today():%Y-%m-%d} · 1/1')):
    text(x, TB + 82, lab, 11, 800, MUTE)
    text(x, TB + 108, val, 17, 800)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
       f'font-family="Barlow, \'Segoe UI\', Arial, sans-serif">' + ''.join(out) + '</svg>')
dst = Path(__file__).resolve().parent.parent / 'outputs' / 'harness-diagram.svg'
dst.write_text(svg, encoding='utf-8')
print(dst)
