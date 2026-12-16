#!/usr/bin/env bash
# From the checkout root, regenerate only X225's 69 split files in scratch.
# Take the final endpoint files from the tested commit, including the proofs.
set -euo pipefail
pin=54830432b243ebbfb0060cfe10508890216a7c57
mkdir -p lean-pressure/scratch
stage=$(mktemp -d lean-pressure/scratch/x225-replay.XXXXXXXX)
mapfile -t inputs < <(git ls-tree -r --name-only "$pin" -- lean-pressure/QS/Proofs |
    grep '/QuarticRigidityHalf' | grep -v '/QuarticRigidityHalfSplit')
git archive "$pin" -- "${inputs[@]}" lean-pressure/gen lean-pressure/QS/Data/RowLiftBase.lean \
    swarm/X151/ellipse_direct.py swarm/X87/boozer.py swarm/X225/generated.txt |
    tar -xf - -C "$stage"
SW_THREADS=1 swarm/sw run "${1:-X225}" -c 'import os, runpy, sys
os.chdir(sys.argv[1])
sys.path[:0] = ["lean-pressure/gen", "."]
runpy.run_path("lean-pressure/gen/quartic_half_split.py", run_name="__main__")
' "$stage" > "$stage/generation.log"
cd "$stage"
grep '^#' generation.log
grep -E '^[0-9a-f]{64}  ' generation.log | cmp - swarm/X225/generated.txt
sha256sum --check --quiet swarm/X225/generated.txt
echo "All 69 generated split files match $pin"
