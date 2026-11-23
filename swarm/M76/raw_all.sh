#!/bin/bash
# Last updated 2026-11-23 08:51 by M76 (Claude Opus 5.5)
# Footing: K77 over Q[tau] directly on qexp's raw J restricted to each line, two stages (uelim2.py).
# Stage-1 targets and K from the mod-p split (scratch/rawsplit.py, rawsplit2.py); stage 2: the rest at K = 1.
# Run from the repository root: bash swarm/M76/raw_all.sh <seeds> [lines]   (logs: swarm/M76/scratch/raw_<line>_*.log)
SEEDS=${1:-0,1,2,3}; LINES=${2:-"g_m16 g_m8 g_8 hzero g_2"}
T15=s1v,s2v,s3v,s4v,s5v,nr2,nr3,nr4,nr5,nr6,ni2,ni3,ni4,ni5,ni6
R6=s6v,s7v,nr7,nr8,ni7,ni8
T13=s1v,s2v,s3v,s4v,nr2,nr3,nr4,nr5,nr6,ni2,ni3,ni4,ni5
R7=s5v,s6v,s7v,nr7,nr8,ni6,ni7
for l in $LINES; do
  case $l in
    hzero) K1=4; A=$T13; B=$R7;;
    g_2) K1=9; A=$T15; B=$R6;;
    *) K1=5; A=$T15; B=$R6;;
  esac
  SW_TIMEOUT=3000 swarm/sw run M76 swarm/M76/uelim2.py raw:$l $K1 $SEEDS $A - > swarm/M76/scratch/raw_${l}_st1_${SEEDS//,/-}.log 2>&1
  SW_TIMEOUT=3000 swarm/sw run M76 swarm/M76/uelim2.py raw:$l 1 $SEEDS $B $A > swarm/M76/scratch/raw_${l}_st2_${SEEDS//,/-}.log 2>&1
done
