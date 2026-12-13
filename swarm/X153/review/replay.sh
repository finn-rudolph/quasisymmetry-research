#!/bin/bash
# From the project root. Drivers import X151 directly from the worktree.
set -eu
export SW_MEM_GB=2 SW_CORES=4-7 SW_THREADS=1 PYTHONDONTWRITEBYTECODE=1
src=swarm/X153
copy=$(mktemp -d /tmp/X153-replay.XXXXXXXX)
cleanup_replay_copy() {
    for file in "$copy"/*.py "$copy"/*.txt; do
        if [[ -f $file ]]; then unlink "$file"; fi
    done
    if [[ -d $copy/temp ]]; then rmdir "$copy/temp"; fi
    rmdir "$copy"
}
trap cleanup_replay_copy EXIT
cp "$src"/*.py "$src"/{n_form,Gscaled}.txt "$copy"
for name in rows horizon lifts directions G P unstable fast; do
    script=verify_$name
    echo "$script"
    start=$EPOCHREALTIME
    swarm/sw run X153 "$copy/$script.py" > "$copy/$script.txt" || { tail -20 "$copy/$script.txt"; exit 3; }
    awk -v t="$start" -v e="$EPOCHREALTIME" 'BEGIN {printf "elapsed %.2f s\n",e-t}'
    tail -1 "$copy/$script.txt"
    diff -u "$src/$script.txt" "$copy/$script.txt" || true
done
cmp "$copy/Gscaled.txt" "$src/Gscaled.txt"
