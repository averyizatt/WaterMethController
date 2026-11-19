"""Connects this project to the shared toolkit in MyElectricalDesigns/pcbkit (do not edit).

The project keeps only what describes THIS board (design.py, layout.py, parts_catalog.py, gen_sch.py,
silk_labels.json).  The tools are small wrappers that run the pcbkit version on this project."""
import os
import runpy
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
for KIT in (os.path.join(HERE, "..", "..", "pcbkit", "kit"),
            r"C:/Users/19707/Documents/MyElectricalDesigns/pcbkit/kit"):
    if os.path.exists(os.path.join(KIT, "kitpaths.py")):
        break
else:
    sys.exit("pcbkit not found - it should be at MyElectricalDesigns/pcbkit")
KIT = os.path.normpath(os.path.abspath(KIT))
os.environ["PCBKIT_PROJECT"] = os.path.normpath(os.path.join(HERE, ".."))
if KIT not in sys.path:
    sys.path.insert(0, KIT)
import kitpaths  # noqa: E402,F401


def run(tool):
    runpy.run_path(os.path.join(KIT, tool), run_name="__main__")
