#!/bin/sh
# Run every simulation in batch mode and print the measurement section of each log.
LT="/c/Users/19707/AppData/Local/Programs/ADI/LTspice/LTspice.exe"
cd "$(dirname "$0")"
for f in ${@:-pump solenoid reverse dump vdrv sensor}; do
  rm -f $f.log $f.raw
  "$LT" -b $f.cir
  echo "=== $f"
  iconv -f UTF-16LE -t UTF-8 $f.log 2>/dev/null | grep -q . && iconv -f UTF-16LE -t UTF-8 $f.log > $f.txt || cp $f.log $f.txt
  grep -a -v -E "^(Date|Total|tnom|temp|method|totiter|traniter|tranpoints|accept|rejected|matrix|fillins|solver|Thread|Matrix|Circuit:|\s*$)" $f.txt
done
