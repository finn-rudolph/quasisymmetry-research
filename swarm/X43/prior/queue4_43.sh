#!/usr/bin/env bash
# Last updated 2026-11-26 17:01 by the prior-art check X43 (Claude Opus 5.5)
# X43 first test, part D: the corner unit utP (theta = T U, localised at T = U = 0) on g0 = 6, the object of M85/CERTP
# (out of memory at 128-380 GB on the cluster in M83's variable order), plain and with the guard weighted, 3 GB cap.
set -u
S=swarm/X43/scratch
r() { local inp=$1 tag=$2 to=$3; shift 3
  SW_TIMEOUT=$((to + 60)) SW_MEM_GB=3 swarm/sw run X43 swarm/X43/prior/run43.py $inp $tag --threads 2 --timeout $to "$@" 2>&1 | grep RUN43; }
echo "== queue4 $(date)"
r $S/units/utP_g6line_g4.ms utP_g4 300 --mode g2
r $S/units/utP_g6line_g1.ms utP_g1 300 --mode g2
echo "== done $(date)"
