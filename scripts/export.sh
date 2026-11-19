#!/bin/sh
# Checks + every output file for this project (runs pcbkit/kit/export.sh).  Save and close KiCad first.
HERE="$(cd "$(dirname "$0")/.." && pwd)"
KIT="$HERE/../pcbkit/kit"
[ -f "$KIT/export.sh" ] || KIT=/c/Users/19707/Documents/MyElectricalDesigns/pcbkit/kit
sh "$KIT/export.sh" "$HERE"
