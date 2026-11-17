#!/usr/bin/env bash
# (AX0_3): triple zero of g, stage 13, slices (about 2 minutes each).  usage: ax0_sweep3.sh <prime>
cd "$(dirname "$0")/../.."
p=$1
for h in 1 -1/2 2 1/3; do
  swarm/M34/ax0_one.sh sw3_${p} 400 --stage 13 --h=$h --s=0 --M 3 --tests base,ay,az,s1,s2,s3,s4,s5,uy3,uy4,uy5,uy6,uy7,uz3,uz4,uz5,uz6,uz7 --prime $p 2>&1 | grep -v BUILT | sed -E 's/\[[0-9]+s,[0-9]+MB\]//g; s/length of basis: +([0-9]+) lead.{0,12}[^|]*/basis \1 /g' | cut -c1-700
done
for hs in "1 1" "2 -1/2" "-1/2 3"; do
  set -- $hs
  swarm/M34/ax0_one.sh sw3_${p} 400 --stage 13 --h=$1 --s=$2 --M 3 --tests base --prime $p 2>&1 | grep -v BUILT | sed -E 's/\[[0-9]+s,[0-9]+MB\]//g' | cut -c1-300
done
