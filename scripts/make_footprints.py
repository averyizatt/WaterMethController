"""Build the project footprint library WaterMeth.pretty.

  XIAO-ESP32-S3-SMD            Seeed's footprint with Seeed's official STEP model attached
  TE_AMPSEAL_776267_14P_Horizontal
                               14-way AMPSEAL header, derived from KiCad's 23-way footprint (1-776087):
                               the family shares one 4 mm staggered pin grid and end geometry, so the 14-way
                               is the 23-way with 12 mm taken out of the middle.  Checked against TE customer
                               drawing 776267 rev B11: overall width 48.80, mounting holes 2.85 dia 29 apart
                               and 6.5 outboard of pin 1, pin holes 1.75.
"""
import os, copy
import _pcbkit  # noqa: F401
from sexp import parse, dump, find, first, Sym

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.normpath(os.path.join(HERE, ".."))
OUT = os.path.join(PROJ, "WaterMeth.pretty")
os.makedirs(OUT, exist_ok=True)
os.makedirs(os.path.join(PROJ, "3dmodels"), exist_ok=True)
STOCK = r"C:/Users/19707/share/kicad/footprints"
SEEED = r"C:/Users/19707/Downloads/New_XIAO_Series_Footprints/Seeed_Studio_XIAO_Series.pretty"


def model(path, offset, rot, scale=(1, 1, 1)):
    return [Sym("model"), path,
            [Sym("offset"), [Sym("xyz")] + list(offset)],
            [Sym("scale"), [Sym("xyz")] + list(scale)],
            [Sym("rotate"), [Sym("xyz")] + list(rot)]]


# ------------------------------------------------------------------ XIAO with 3D model
XIAO_MODEL = dict(offset=(15.1, 8.5, 0.9), rot=(-90, 0, -90))
fp = parse(open(os.path.join(SEEED, "XIAO-ESP32-S3-SMD.kicad_mod"), encoding="utf8").read())
fp[:] = [x for x in fp if not (isinstance(x, list) and x and x[0] == "model")]
fp.append(model("${KIPRJMOD}/3dmodels/XIAO-ESP32S3.step", XIAO_MODEL["offset"], XIAO_MODEL["rot"]))
open(os.path.join(OUT, "XIAO-ESP32-S3-SMD.kicad_mod"), "w", encoding="utf8", newline="\n").write(dump(fp) + "\n")

# ------------------------------------------------------------------ AMPSEAL 14-way
SHIFT = 12.0          # 23-way pin field is 28 mm wide, 14-way is 16 mm
src = parse(open(os.path.join(STOCK, "Connector_TE-Connectivity.pretty",
                              "TE_AMPSEAL_1-776087-x_3Rows_23_P0.4mm_Horizontal.kicad_mod"), encoding="utf8").read())
NAME = "TE_AMPSEAL_776267_14P_Horizontal"


def num(v):
    return Sym(("%.4f" % v).rstrip("0").rstrip("."))


def shift_x(node):
    """Move every coordinate on the right-hand half of a graphic 12 mm to the left."""
    for item in node:
        if isinstance(item, list) and item:
            if item[0] in ("start", "end", "xy", "center", "mid", "at") and len(item) >= 3:
                x = float(item[1])
                if x > 14.0:
                    item[1] = num(x - SHIFT)
            else:
                shift_x(item)


out = []
row_x = {0.0: [0, 4, 8, 12, 16], 4.0: [2, 6, 10, 14], 8.0: [0, 4, 8, 12, 16]}
numbering = {}
n = 0
for y in (0.0, 4.0, 8.0):
    for x in row_x[y]:
        n += 1
        numbering[(float(x), y)] = str(n)
for item in src:
    if not isinstance(item, list):
        out.append(NAME if item == src[1] else item)
        continue
    kind = item[0]
    if kind == "model":
        continue
    if kind == "pad":
        at = first(item, "at")
        x, y = float(at[1]), float(at[2])
        if item[1] == "":                      # mounting holes
            if x > 14.0:
                at[1] = num(x - SHIFT)
            out.append(item)
        elif (x, y) in numbering:
            item[1] = numbering[(x, y)]
            out.append(item)
        continue
    if kind == "descr":
        item[1] = "TE AMPSEAL 14-way right-angle PCB header 776267-1 / 1-776267-1 (3 rows 5+4+5, 4 mm pitch)"
    elif kind == "tags":
        item[1] = "TE 776267 AMPSEAL 14"
    elif kind == "property" and item[1] == "Value":
        item[2] = NAME
    if kind in ("fp_line", "fp_rect", "fp_poly", "fp_circle", "fp_arc", "fp_text", "property"):
        shift_x(item)
    out.append(item)
# simplified body envelope (TE's own STEP needs a TE account); the .wrl is written in millimetres
out.append(model("${KIPRJMOD}/3dmodels/AMPSEAL_14_envelope.wrl", (0, 0, 0), (0, 0, 0), (0.3937, 0.3937, 0.3937)))
open(os.path.join(OUT, NAME + ".kicad_mod"), "w", encoding="utf8", newline="\n").write(dump(out) + "\n")


def box(x1, y1, x2, y2, z1, z2, rgb):
    """Footprint coordinates (y down) -> VRML box (y up)."""
    cx, cy, cz = (x1 + x2) / 2, -(y1 + y2) / 2, (z1 + z2) / 2
    return ("Transform { translation %.3f %.3f %.3f children [ Shape { appearance Appearance { material Material "
            "{ diffuseColor %.2f %.2f %.2f } } geometry Box { size %.3f %.3f %.3f } } ] }\n"
            % (cx, cy, cz, rgb[0], rgb[1], rgb[2], x2 - x1, abs(y2 - y1), z2 - z1))


wrl = "#VRML V2.0 utf8\n# Simplified envelope of the TE AMPSEAL 14-way header (not TE's model)\n"
wrl += box(-8.8, -2.05, 24.8, 13.5, 0.0, 17.0, (0.12, 0.12, 0.12))        # body on the board
wrl += box(-16.4, 7.3, 32.4, 16.55, 0.0, 18.1, (0.12, 0.12, 0.12))        # mounting flange
wrl += box(-7.7, 16.55, 23.7, 35.85, 1.5, 16.5, (0.16, 0.16, 0.16))       # mating shroud beyond the board edge
open(os.path.join(PROJ, "3dmodels", "AMPSEAL_14_envelope.wrl"), "w", encoding="utf8", newline="\n").write(wrl)

open(os.path.join(PROJ, "fp-lib-table"), "w", encoding="utf8", newline="\n").write(
    '(fp_lib_table\n  (version 7)\n  (lib (name "WaterMeth")(type "KiCad")(uri "${KIPRJMOD}/WaterMeth.pretty")(options "")(descr "Project footprints"))\n)\n')
print("wrote", OUT)


# ------------------------------------------------------------------ AMPSEAL 14-way VERTICAL (776261)
# Built from TE's own data for 776261-1:
#   customer drawing 776261 rev B - recommended PC board layout: 14 holes dia 1.75, 4 mm pitch, rows 4 mm
#       apart, middle row offset 2 mm, no mounting holes in the board (the flange screws to the panel)
#   official STEP model C-0776261-01-3 - pins at x = 0/4/8/12/16 (outer rows) and 2/6/10/14 (middle row),
#       flange 48.8 x 32.1, housing on the board 44.4 x 18.1 (offset 1.75 mm to one side of the pin field),
#       thick part of the flange 7.7 mm above the board, outer flange 14.2 mm above the board
# The courtyard is the 48.8 x 25.2 area that is closer than 8 mm to the board, taken symmetrically so it
# holds whichever way round the housing's offset is.  The 3D model is TE's STEP file.
VNAME = "TE_AMPSEAL_776261_14P_Vertical"
vsrc = parse(open(os.path.join(OUT, NAME + ".kicad_mod"), encoding="utf8").read())
CX, CY = 8.0, 4.0                       # centre of the pin field
FL = (CX - 24.4, CY - 16.05, CX + 24.4, CY + 16.05)    # flange outline (14 mm above the board)
KEEP = (CX - 24.4, CY - 12.6, CX + 24.4, CY + 12.6)    # housing + low part of the flange
BODY = (CX - 22.2, CY - 10.8, CX + 22.2, CY + 7.3)     # housing where it sits on the board


def rect(layer, bx, width, grow=0.0):
    x1, y1, x2, y2 = bx[0] - grow, bx[1] - grow, bx[2] + grow, bx[3] + grow
    return [Sym("fp_rect"), [Sym("start"), num(x1), num(y1)], [Sym("end"), num(x2), num(y2)],
            [Sym("stroke"), [Sym("width"), width], [Sym("type"), Sym("solid")]], [Sym("fill"), Sym("no")],
            [Sym("layer"), layer]]


vout = []
for item in vsrc:
    if not isinstance(item, list):
        vout.append(VNAME if item == vsrc[1] else item)
        continue
    kind = item[0]
    if kind in ("fp_line", "fp_rect", "fp_poly", "fp_circle", "fp_arc", "fp_text", "model"):
        continue
    if kind == "pad" and item[1] == "":
        continue                          # no board mounting holes on the vertical header
    if kind == "descr":
        item[1] = "TE AMPSEAL 14-way vertical PCB header 776261 (3 rows 5+4+5, 4 mm pitch), panel mounted"
    elif kind == "tags":
        item[1] = "TE 776261 AMPSEAL 14 vertical"
    elif kind == "property" and item[1] == "Value":
        item[2] = VNAME
    vout.append(item)
vout += [rect("F.Fab", FL, 0.1), rect("F.Fab", BODY, 0.1), rect("F.SilkS", KEEP, 0.15, 0.1),
         rect("F.CrtYd", KEEP, 0.05, 0.5),
         [Sym("fp_circle"), [Sym("center"), num(-2.6), num(0)], [Sym("end"), num(-2.3), num(0)],
          [Sym("stroke"), [Sym("width"), 0.3], [Sym("type"), Sym("solid")]], [Sym("fill"), Sym("yes")],
          [Sym("layer"), "F.SilkS"]]]
# Pin numbering / orientation, worked out from TE's two official STEP models:
#   - both headers have the same keying rib on the mating face;
#   - in the right-angle model (776267) the rib is on the side away from the board, i.e. on the contact row
#     that comes down furthest from the board edge - pins 1..n in KiCad's AMPSEAL footprint, pin 1 on the
#     left when you look into the mating face with the rib at the top;
#   - in the vertical model the rib is at +y, which this footprint places on the row-1 side.
# So: rib towards row 1 (pins 1-5), pin 1 at the left end of that row seen from above.
vout.append([Sym("fp_text"), Sym("user"), "KEY RIB THIS SIDE - PIN 1", [Sym("at"), num(CX), num(KEEP[1] + 1.0)],
             [Sym("layer"), "F.SilkS"],
             [Sym("effects"), [Sym("font"), [Sym("size"), 1.0, 1.0], [Sym("thickness"), 0.16]]]])
vout.append([Sym("fp_text"), Sym("user"), "1", [Sym("at"), num(-2.6), num(-1.6)], [Sym("layer"), "F.SilkS"],
             [Sym("effects"), [Sym("font"), [Sym("size"), 1.0, 1.0], [Sym("thickness"), 0.16]]]])
vout.append([Sym("fp_text"), Sym("user"), "14", [Sym("at"), num(18.9), num(9.6)], [Sym("layer"), "F.SilkS"],
             [Sym("effects"), [Sym("font"), [Sym("size"), 1.0, 1.0], [Sym("thickness"), 0.16]]]])
# TE's STEP: origin at the centre of the pin field on the mating face, pins pointing to -z, housing feet at
# z = -36.2.  Lift it so the feet sit on the board.
vout.append(model("${KIPRJMOD}/3dmodels/TE_776261-1.step", (CX, -CY, 36.2), (0, 0, 0)))
open(os.path.join(OUT, VNAME + ".kicad_mod"), "w", encoding="utf8", newline="\n").write(dump(vout) + "\n")
print("wrote", VNAME)
