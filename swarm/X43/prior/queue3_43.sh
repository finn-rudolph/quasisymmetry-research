#!/usr/bin/env bash
# Last updated 2026-11-26 16:57 by the prior-art check X43 (Claude Opus 5.5)
# X43 first test, part C: X2's baseline, the a3vwt family generated from the plane rows on the line g0 = 6 (a check of
# gen43.py against M83's input: same basis size and leading monomials), and the a3vwt family with (h0, g0) BOTH ring
# variables (the first plane probe of swarm/M85/REVIEW.md Open ends 3), plain and with the guard weighted.
set -u
S=swarm/X43/scratch
timeout 1500 bash -c "until grep -q '== done' $S/queue2_log.txt; do sleep 10; done"
r() { local inp=$1 tag=$2 to=$3; shift 3
  SW_TIMEOUT=$((to + 60)) SW_MEM_GB=3 swarm/sw run X43 swarm/X43/prior/run43.py $inp $tag --threads 2 --timeout $to "$@" 2>&1 | grep RUN43; }
echo "== queue3 $(date)"
swarm/sw run X43 swarm/M104/prof104.py swarm/M83/scratch/t1cert_g6_65521_X2_k1.ms --par t --rekummer $S/units/X2_g1.ms --w zg=1 2>&1 | grep -v '^\[sw\]' | grep -v rekummer
r $S/units/X2_g1.ms X2_g1 600 --mode g2
r $S/a3vwt_g6line.ms a3vwt_g6line_g1 300 --mode g2
r $S/a3vwt_plane_g1.ms a3vwt_plane_g1 900 --mode g2
swarm/sw run X43 swarm/M104/prof104.py $S/a3vwt_plane_g1.ms --par h0,g0 --rekummer $S/a3vwt_plane_g4.ms --w zg=4 2>&1 | grep -v '^\[sw\]' | grep -v rekummer
r $S/a3vwt_plane_g4.ms a3vwt_plane_g4 900 --mode g2
echo "== done $(date)"
