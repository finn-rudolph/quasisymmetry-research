#!/usr/bin/env bash
# Run from the repository root under the X312 assignment.
set -eu
export SW_CORES=8-11 SW_THREADS=1 SW_ULIMIT=1 SW_MEM_GB=2
base=swarm/X312
out=$base/review
tmp=$(mktemp -d "$out/verify.XXXXXX")
trap 'rm -rf "$tmp"' EXIT
cp "$base"/brief/*.py "$tmp"
# Replace only the repository root calculation after relocating the copies.
sed -i 's/^ROOT = .*/ROOT = os.getcwd()/' "$tmp"/{cases,sources}.py
start=$SECONDS
{
    swarm/sw run X312 -u "$tmp/groups.py"
    printf '\n'
    swarm/sw run X312 -u "$tmp/cases.py"
} > "$tmp/proxy"
sed '/^#/d' "$base/brief/first_test.txt" > "$tmp/expected"
diff -u "$tmp/expected" "$tmp/proxy"
echo "first_test MATCH $((SECONDS-start))s"
cp swarm/X157/review/derive.py "$tmp"
start=$SECONDS
PYTHONPATH=$PWD/swarm/X157 swarm/sw run X312 -u "$tmp/derive.py" > "$tmp/rankone.txt"
cmp "$out/rankone.txt" "$tmp/rankone.txt"
echo "X157 independent derivation MATCH $((SECONDS-start))s"
start=$SECONDS
PYTHONPATH=$PWD/swarm/X312 swarm/sw run X312 -u "$out/frenet.py" > "$tmp/frenet.txt"
cmp "$out/frenet.txt" "$tmp/frenet.txt"
echo "Frenet reconstruction MATCH $((SECONDS-start))s"
swarm/sw run X312 -u "$out/tracked.py"
