#!/usr/bin/env bash
# M105 prior-art check: guard-weight calibration on one random line of today's cluster units (read-only copies of
# their inputs in swarm/M105/scratch/), in the units' own mode (exact -g 2 -l 2, no pair cap), with M104's cal104.py.
# Last updated 2026-11-26 19:04 by the prior-art check of M105 (Claude Opus 5.5)
# usage (from the repository root): bash swarm/M105/prior/lines105.sh <which ...>
#   g0e          M93's gate unit 'edge g0, k = 3' (unitedge.py --edge g0 --k 3 --write-only 1 from M88's
#                core3_65521.pkl; sha256 cee6635e as in swarm/M93/prior/runs/cluster_gate_inputs.txt), parameters
#                t (h0), v (s0), guard zg; guards 1, 2, M (median 3), 4, 8
#   Z2 Bs utT vtT a2vwt nr3wt Z2P   X43's PLANEBOUND units at guard weight 1 (swarm/X43/scratch/phase1/<u>_cert_g1.ms,
#                sha256 as in swarm/X43/cluster/hashes.txt), parameters h0, g0, guard zg; guards 1, 4
# Each run: swarm/sw run M105 (cores 12-15, 4 threads), msolve capped at 3.0-3.5 GB, a variant stopped at 3x the best
# wall time of its line (unfinished then, never ranked); output swarm/M105/prior/cal_<which>.txt, the per-run JSON
# lines and F4 profiles in swarm/M105/scratch/cal/<which>/ (regenerable).
set -uo pipefail
run() { local w=$1; shift; echo "== $w: cal104.py $*" > swarm/M105/prior/cal_$w.txt
  SW_MEM_GB=${MEM:-4} SW_TIMEOUT=3600 swarm/sw run M105 swarm/M104/cal104.py "$@" --tag "$w" \
    --out swarm/M105/scratch/cal/$w --mode g2 --linalg 2 --pairs 0 --scales 1 --slack 3 2>&1 \
    | grep -v '^\[sw\]' >> swarm/M105/prior/cal_$w.txt; echo "rc=${PIPESTATUS[0]}" >> swarm/M105/prior/cal_$w.txt; }
for w in "$@"; do
  case $w in
    g0e) MEM=5 run g0e swarm/M105/scratch/m93/unitedge_g0_k3.ms --par t,v --guard zg --line random \
           --guards 1,2,M,4,8 --cap 3.5 --timeout 900 ;;
    Z2|Bs|utT|vtT|a2vwt|nr3wt|Z2P) run $w swarm/M105/scratch/x43/${w}_cert_g1.ms --par h0,g0 --guard zg \
           --line random --guards 1,4 --no-extend --cap 3.0 --timeout 240 ;;
    *) echo "lines105: unknown $w"; exit 64 ;;
  esac
done
