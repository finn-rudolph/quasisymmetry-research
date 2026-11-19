#!/bin/bash
# Last updated 2026-11-19 05:48 by M47 (Claude Opus 5.5)
# M47/G4 step 2 (generator for gen_solve.sh): assemble the four-parameter stage-10 export (nr2 = 0; coordinates
# hh, g0, c0, p0) from the points of step 1, check it against two direct engine runs off the grid (exit 1 on a
# mismatch), and write the four msolve inputs of derive.sh into <outdir>.
# Usage (repository root): bash swarm/M47/cluster/g4_solve.sh <prime> <outdir>
set -eu
P=$1; OUT=$2
mkdir -p "$OUT"
python -B swarm/M47/interp.py assemble --coords hc --L 10 --p "$P" --zero nr2 --sym hh,g0,c0,p0 --D 11
python -B swarm/M47/interp.py check --coords hc --L 10 --p "$P" --zero nr2 --sym hh,g0,c0,p0 --D 11 --npts 2
bash swarm/M47/cluster/derive.sh "$P" "$OUT" G4_$P --hh sym --g0 sym --c0 sym --p0 sym
