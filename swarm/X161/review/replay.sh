#!/usr/bin/env bash
set -euo pipefail
d=swarm/X161/review
work=$(mktemp -d "$d/run.XXXXXX")
trap 'rm -rf -- "$work"' EXIT
mkdir "$work/X161"
for i in X151 X152; do ln -s "$PWD/swarm/$i" "$work/$i"; done
cp -r swarm/X161/{brief,*.py,*.txt} "$work/X161/"
export SW_THREADS=1 SW_CORES=0-3 SW_MEM_GB=3 SW_ULIMIT=1
sed "s|^here=swarm/X161$|here=$work/X161|" swarm/X161/check.sh >"$work/check.sh"
time bash "$work/check.sh" | tee "$work/out"
cmp "$work/out" "$work/X161/check.txt"
time swarm/sw run X161 -u "$work/X161/brief/pilot.py" > "$work/out"
cmp "$work/out" "$work/X161/brief/pilot.txt"
echo 'pilot matches'
