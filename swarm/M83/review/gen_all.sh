#!/bin/bash
# Last updated 2026-11-24 11:12 by the referee of M83 (Claude Opus 5.5)
# regenerate the line systems g6_N10_<P>.json at the validation primes and the first 28 CRT primes into $SP
cd "$(dirname "$0")/../../.." || exit 1
. swarm/M83/work/units.sh
SP=$1
for P in 65521 65519 1000003 ${CRT28//,/ }; do
  [ -s $SP/g6_N10_$P.json ] && continue
  M72_SCR=$SP SW_TIMEOUT=120 swarm/sw run M83 swarm/M72/prior/chart72.py --chart N --ratio 1 --stage 10 --p $P --line 0,1,6,0 --out g6_$P --json $SP/g6_N10_$P.json > /dev/null 2>&1 || echo "gen failed $P"
  rm -f $SP/g6_$P.ms
done
echo GEN DONE $(ls $SP/g6_N10_*.json | wc -l)
