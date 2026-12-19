#!/usr/bin/env bash
# Run from repository root. Copies preserve parents[1].
set -eu
export SW_CORES=8-11 SW_THREADS=1 SW_ULIMIT=1 SW_MEM_GB=2
base=swarm/X312
out=$base/review
tmp=$(mktemp -d "$out/check.XXXXXX")
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/X312"
cp "$base"/*.py "$tmp/X312/"
for dir in M185 X152 X157; do ln -s "$PWD/swarm/$dir" "$tmp/$dir"; done
# Exclude the referee report from the lane document audit.
sed -i 's/skip={/skip={"REVIEW.md",/' "$tmp/X312/audit.py"
start=$SECONDS
for file in "$tmp"/X312/*.py; do
    name=$(basename "$file" .py)
    case "$name" in gram|boundeval) continue;; esac
    before=$SECONDS
    if ! swarm/sw run X312 -u "$file" > "$tmp/log" 2>&1; then
        tail -n 15 "$tmp/log"; exit 3
    fi
    if ! cmp -s "$base/$name.txt" "$tmp/log"; then
        diff -u "$base/$name.txt" "$tmp/log" | head -n 25
        exit 3
    fi
    echo "$name MATCH $((SECONDS-before))s"
done
echo "Total $((SECONDS-start))s"
