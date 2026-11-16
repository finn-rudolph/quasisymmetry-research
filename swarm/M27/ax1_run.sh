#!/usr/bin/env bash
# usage: ax1_run.sh <L> <h0> <g0> <p> [extra args for ax1_axis_orders.py]
# axis-type point, zero strain at the point; which Taylor coefficients of s, U are forced to 0 at nominal stage L?
cd "$(dirname "$0")/../.."
L=$1; h0=$2; g0=$3; p=$4; shift 4
tag=ax1_${h0}_${g0}_$p
SW_TIMEOUT=1700 swarm/sw run M27 swarm/M27/ax1_axis_orders.py --L $L --h0 $h0 --g0 $g0 --p $p --tag $tag "$@" | grep -v EXPORTED
for f in swarm/M27/runs/${tag}_L${L}_*.ms; do
  swarm/M27/msrun.sh $f 300 3 | sed 's/^msrun: //'
  rm -f $f $f.out
done
