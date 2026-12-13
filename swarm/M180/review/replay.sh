#!/bin/bash
# Run from the project root, one at a time. The failed flat_mode_ff threshold is expected.
set -u
export SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 SW_CORES=8-11
lane=swarm/M180
dir=$(mktemp -d "$lane/review/tmp.XXXXXX") || exit 1
trap 'rm -f "$dir"/*.py "$dir"/*.out; rmdir "$dir"' EXIT
status=0
for src in "$lane"/{brief,checks}/*.py; do
    name=$(basename "$src" .py)
    cp "$src" "$dir/$name.py" || exit 1
    start=$(date +%s%N)
    swarm/sw run M180 "$dir/$name.py" >"$dir/$name.out"
    code=$?
    end=$(date +%s%N)
    expected=0
    if [[ "$name" == flat_mode_ff ]]; then expected=1; fi
    if [[ $code != $expected ]]; then status=1; fi
    printf '%-18s %6d ms  exit %d  ' "$name" "$(((end-start)/1000000))" "$code"
    if cmp -s "$dir/$name.out" "${src%.py}.txt"; then
        echo identical
    else
        echo differences
        diff -u "${src%.py}.txt" "$dir/$name.out" | head -40
        status=1
    fi
done
exit "$status"
