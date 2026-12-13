#!/usr/bin/env bash
set -eu
export SW_MEM_GB=2 SW_THREADS=1 SW_CORES=4-7 PYTHONDONTWRITEBYTECODE=1
base=swarm/X158/review
work=$(mktemp -d "$base/pilot.XXXXXXXX")
git archive 6178d50 swarm/X158 | tar -x -C "$work"
for lane in X151 X152 X153 X159 X160; do
    ln -s "$PWD/swarm/$lane" "$work/swarm/$lane"
done
root=$work/swarm/X158
/usr/bin/time -f '%e s %M kB' swarm/sw run X158 "$root/boundary.py" 11 0 20 >"$work/run"
grep '^Singular ' "$work/run"
grep -E '^(size|minimal|boundary pilot)' "$work/run" >"$work/found"
grep -E '^(size|minimal|boundary pilot)' "$root/pilot.txt" >"$work/expect"
diff -u "$work/expect" "$work/found"
echo 'Two-prime pilot sizes and minimal products match'
rm -r "$work"
