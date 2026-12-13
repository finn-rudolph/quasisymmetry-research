#!/bin/bash
set -eu
d=swarm/X159/review
export SW_CORES=8-11 SW_MEM_GB=2 SW_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for arg in "$@"; do
    /usr/bin/time -f '%e s, peak %M KiB' swarm/sw run X159 -u "$d/$arg.py" > "$d/$arg.txt" 2>&1 || { tail -20 "$d/$arg.txt"; exit 3; }
    cat "$d/$arg.txt"
done
