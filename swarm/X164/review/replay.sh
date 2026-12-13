#!/usr/bin/env bash
# From the repository root. Serial jobs on the X164 referee allocation.
set -euo pipefail
export SW_CORES=8-11 SW_THREADS=1 SW_MEM_GB=2
lane=swarm/X164
review=$lane/review
copy=$(mktemp -d "$review/copy.XXXXXX")
trap 'rm -f "$copy/check5.py" "$copy/slope.py" "$copy/check5.txt" "$copy/slope.txt"; rmdir "$copy"' EXIT
sed 's/resolve().parents\[1\]/resolve().parents[3]/' "$lane/check5.py" > "$copy/check5.py"
cp "$lane/slope.py" "$copy/"
for name in check5 slope; do
    time swarm/sw run X164 -B -u "$copy/$name.py" > "$copy/$name.txt" 2>&1
    cmp "$copy/$name.txt" "$lane/$name.txt"
    echo "$name reproduced byte for byte"
done
for name in poles verify; do
    time swarm/sw run X164 -B -u "$review/$name.py" > "$review/$name.txt" 2>&1
    tail -1 "$review/$name.txt"
done
