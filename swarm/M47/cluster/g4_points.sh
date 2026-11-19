#!/bin/bash
# Last updated 2026-11-19 04:00 by M47 (Claude Opus 5.5)
# M47/G4 step 1: numeric engine runs at the interpolation nodes (restart-safe: existing point files are skipped).
# Usage (repository root): bash swarm/M47/cluster/g4_points.sh <prime> <chunk> <nchunks>
set -eu
python -B swarm/M47/interp.py work --coords hc --L 10 --p "$1" --zero nr2 --sym hh,g0,c0,p0 --D 11 --chunk "$2" --nchunks "$3"
