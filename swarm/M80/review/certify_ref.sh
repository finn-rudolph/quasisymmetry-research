#!/usr/bin/env bash
# Last updated 2026-11-23 13:41 by the referee of M80 (Claude Opus 5.5): copy of swarm/M80/certify.sh with the floc logs written to swarm/M80/review/
# Theorem C (theorem.md) for one prime l: every step for U1, U2, U3 over M76's eight chart orders.
# usage (from the repository root): swarm/M80/certify.sh <l>      (writes to stdout)
set -u
L=$1
F="swarm/M76/scratch/chart2_K2_0.json swarm/M76/scratch/chart2_K2_1-2-3.json swarm/M76/scratch/chart2_K2_4-5-6-7.json"
D=swarm/M80/decided_M76.txt
PY=".venv/bin/python"
echo "### certify.sh l = $L   $(date '+%F %T')"
sha256sum $F
for T in U1 U2 U3; do
  echo "=== $T: step 1, integrality (global tropical test)"
  $PY swarm/M80/tropint.py $T $L $D $F | grep -v "order #"
  $PY swarm/M80/infpar.py $T $L $D $F
  echo "=== $T: step 2, local tests at the points at infinity"
  for X in 1/2 3/8; do $PY swarm/M80/tropint.py $T $L $D $F --infpar $X | grep -v "order #"; done
  for X in 2 6/5; do $PY swarm/M80/tropint.py $T $L $D $F --infz $X | grep -v "order #"; done
  echo "=== $T: step 3, enumeration and ranks"
  $PY swarm/M80/floc.py $T $L 96 $D $F > swarm/M80/review/floc_${T}_$L.txt 2>&1
  grep -c "orbit" swarm/M80/review/floc_${T}_$L.txt | sed 's/^/orbit lines: /'
  $PY swarm/M80/lowrank.py swarm/M80/review/floc_${T}_$L.txt $L
  echo "=== $T: step 4, local tests at the low-rank orbits"
  for P in -8,40 0,-1 0,16 0,24 2,0; do $PY swarm/M80/tropint.py $T $L $D $F --at $P | grep -v "order #"; done
  $PY swarm/M80/tropint.py $T $L $D $F --blowup 0,-1,-501/160 | grep -v "order #"
done
echo "### done $(date '+%F %T')"
