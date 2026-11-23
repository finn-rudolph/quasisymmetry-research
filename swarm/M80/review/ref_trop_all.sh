#!/usr/bin/env bash
# Last updated 2026-11-23 13:41 by the referee of M80 (Claude Opus 5.5)
# Runs the referee's ref_trop.py in every mode for U1-U3 at one prime.  usage: ref_trop_all.sh <l>
L=$1
F="swarm/M76/scratch/chart2_K2_0.json swarm/M76/scratch/chart2_K2_1-2-3.json swarm/M76/scratch/chart2_K2_4-5-6-7.json"
D=swarm/M80/decided_M76.txt
echo "### ref_trop_all.sh l = $L  $(date '+%F %T')"
for T in U1 U2 U3; do
  for M in global infpar:1/2 infpar:3/8 infz:2 infz:6/5 at:-8,40 at:0,-1 at:0,16 at:0,24 at:2,0 blowup:0,-1,-501/160; do
    .venv/bin/python swarm/M80/review/ref_trop.py $T $L $D $M $F 2>&1
  done
done
echo "### done $(date '+%F %T')"
