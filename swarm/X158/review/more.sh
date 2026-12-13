#!/usr/bin/env bash
# Run after rerun.sh on its copy from the repository root.
set -eu
export SW_MEM_GB=2 SW_THREADS=1 SW_CORES=4-7 PYTHONDONTWRITEBYTECODE=1
root=$(awk '/^Working copy / {print $3}' swarm/X158/review/replay.txt)
mkdir -p "$root/scratch/extra"
for name in both vertical second positive_r tilt fiber; do
    out=$root/scratch/extra/$name.txt
    target=$name
    if [[ $name == both ]]; then target=both_core; fi
    /usr/bin/time -f "$name %e s %M kB" swarm/sw run X158 "$root/$name.py" >"$out"
    cmp "$root/$target.txt" "$out"
    echo "$name matches $target.txt"
done
