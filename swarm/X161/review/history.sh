#!/usr/bin/env bash
# Only the three computations specific to the superseded Q4 argument.
set -euo pipefail
work=$(mktemp -d swarm/X161/review/old.XXXXXX)
trap 'rm -rf -- "$work"' EXIT
git archive 6fbead5 swarm/X161 | tar -xf - -C "$work"
for lane in X151 X152; do ln -s "$PWD/swarm/$lane" "$work/swarm/$lane"; done
cd_dir="$work/swarm/X161"
for stage in rows slopes growing; do
    SW_THREADS=1 SW_ULIMIT=1 SW_CORES=0-3 SW_MEM_GB=3 swarm/sw run X161 -u "$cd_dir/$stage.py" > "$work/out"
    cmp "$work/out" "$cd_dir/$stage.txt"
    echo "matched 6fbead5 $stage"
done
