#!/usr/bin/env bash
# (AX0_M) for a zero of g of order M >= 1 at the crossing, (chi,u) model, g_M free (guard), h (and s) on slices.
# usage: ax0_sweep2.sh <M> <stage> <prime> <targets for part ii>
cd "$(dirname "$0")/../.."
M=$1; L=$2; p=$3; tg=$4
for h in 1 -1 2 1/2 -3/2 1/3 5 2/3 1/8 3/7 0; do
  swarm/M34/ax0_one.sh sw2_${M}_${p} 300 --stage $L --h=$h --s=0 --M $M --tests base,$tg --prime $p 2>&1 | grep -v BUILT | sed -E 's/\[[0-9]+s,[0-9]+MB\]//g; s/length of basis: +([0-9]+) lead.{0,12}[^|]*/basis \1 /g' | cut -c1-600
done
for hs in "1 1" "1 -1" "2 1/2" "-1/2 2" "3 -2/3" "1/3 5" "2 2" "1/8 1" "0 1" "0 -1/2"; do
  set -- $hs
  swarm/M34/ax0_one.sh sw2_${M}_${p} 300 --stage $L --h=$1 --s=$2 --M $M --tests base --prime $p 2>&1 | grep -v BUILT | sed -E 's/\[[0-9]+s,[0-9]+MB\]//g' | cut -c1-300
done
