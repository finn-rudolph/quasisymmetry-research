#!/usr/bin/env bash
# From the repository root. Every calculation goes through the lane runner.
set -u
base=swarm/X312
mkdir -p "$base/scratch/rerun" || exit 3
export SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1
for prog in "$base"/*.py
do
    name=$(basename "$prog" .py)
    case "$name" in
        boundeval|gram|audit) continue ;;  # libraries and the separate documentation check
    esac
    file="$base/scratch/rerun/$name.txt"
    if ! swarm/sw run X312 -u "$prog" > "$file" 2>&1
    then
        printf 'FAIL %s from the lane runner\n' "$name"
        tail -n 12 "$file"
        exit 3
    fi
    if ! cmp -s "$file" "$base/$name.txt"
    then
        printf 'DIFF %s from retained output\n' "$name"
        diff -u "$base/$name.txt" "$file" | head -n 24
        exit 3
    fi
    printf 'MATCH %s\n' "$name"
done
printf 'PASS. All mathematical scripts completed and matched retained output.\n'
