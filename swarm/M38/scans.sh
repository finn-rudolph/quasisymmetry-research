#!/usr/bin/env bash
# M38: near-miss map along the degenerate limits, from interior minima of run A3 (see scan.py).
# usage (repository root): bash swarm/M38/scans.sh  > swarm/M38/runs/scans.txt
SRC=${1:-swarm/M38/runs/A3_w1_001.npz}
IDX=${2:-6}
run() { SW_TIMEOUT=1500 swarm/sw run M38 swarm/M38/scan.py --src $SRC --idx $IDX "$@" 2>&1 | grep -v '^\[sw\]'; }
echo "### logw (W0 -> 0), normaliser |G0|^.25 |H|^.75, walls a <= 4, sigma >= 0.1"
run --kind logw --step 0.3 --nstep 12 --beta 0 --gamma 0.25 --sig 0.1 --amax 4
echo "### logg (G0 -> 0), normaliser |W0|^(1/4) |H|^.25, walls a <= 4, sigma >= 0.1"
run --kind logg --step 0.4 --nstep 10 --beta 0.75 --gamma 0 --sig 0.1 --amax 4
echo "### loga (a -> oo and a -> 0), normaliser |W0|^(1/4) |G0|^(1/4), wall sigma >= 0.1 only"
run --kind loga --step 0.35 --nstep 10 --beta 0.75 --gamma 0.25 --sig 0.1 --amax 0
echo "### logh (|H|/|S| -> oo: symmetric limit, and -> 0: uniform field), normaliser as in the search, wall a <= 4 only"
run --kind logh --step 0.35 --nstep 10 --beta 0.75 --gamma 0.25 --sig 0 --amax 4
