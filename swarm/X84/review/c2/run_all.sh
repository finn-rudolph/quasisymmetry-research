#!/usr/bin/env bash
# Referee checks of the X84 continuation (5 Dec). From anywhere; outputs in this directory.
cd "$(dirname "$0")/../../../.."
O=swarm/X84/review/c2
run() { local out=$1; shift; local s=$(date +%s); SW_TIMEOUT=3000 SW_MEM_GB=3 swarm/sw run X84 "$@" > $O/$out 2>&1; echo "$out exit $? $(( $(date +%s) - s )) s: $*" >> $O/TIMES.txt; }
rm -f $O/TIMES.txt
# affine forced tie: balanced value (own parametrisation, general profile) and spot speeds (actual derivation)
run own_tie_balanced.txt swarm/X84/review/c2/own_tie.py 2 2 3 3 general
run own_tie_p2.txt swarm/X84/review/c2/own_tie.py 2 3 4 3 general
run own_tie_p3.txt swarm/X84/review/c2/own_tie.py 2 5 6 3 general
run own_tie_p7_4.txt swarm/X84/review/c2/own_tie.py 4 5 7 5 general
run own_tie_p5_4.txt swarm/X84/review/c2/own_tie.py 4 3 5 5 general
run own_tie_p5_4_K0.txt swarm/X84/review/c2/own_tie.py 4 3 5 5 Kzero
# affine forced tie: uniform frozen-speed computation, L an indeterminate
run own_uniform.txt swarm/X84/review/c2/own_uniform.py
# stationary-affine conic
run own_conic_7_5_fixed.txt swarm/X84/review/c2/own_conic.py 5 7 10 8 1 2 fixed
run own_conic_7_5_general.txt swarm/X84/review/c2/own_conic.py 5 7 10 8 1 2 general
run own_conic_7_5_reflect.txt swarm/X84/review/c2/own_conic.py 5 7 10 8 1 2 general reflect
run own_conic_4_3_general.txt swarm/X84/review/c2/own_conic.py 3 4 6 7 1 2 general
run own_conic_p3_7_3.txt swarm/X84/review/c2/own_conic.py 3 7 9 6 1 2 general
run own_conic_p3_9_4.txt swarm/X84/review/c2/own_conic.py 4 9 12 10 1 2 general
run own_conic_p3_2_5_6.txt swarm/X84/review/c2/own_conic.py 6 5 9 13 1 2 general
run own_conic_p3_2_5_6_K0.txt swarm/X84/review/c2/own_conic.py 6 5 9 13 1 2 Kzero
run own_conic_p3_m1.txt swarm/X84/review/c2/own_conic.py 1 1 3 6 1 2 general
run own_conic_p3_m2.txt swarm/X84/review/c2/own_conic.py 1 2 3 5 1 2 general
run own_conic_p2_m1.txt swarm/X84/review/c2/own_conic.py 1 1 2 4 1 2 general
run own_conic_omF4.txt swarm/X84/review/c2/own_conic.py 5 7 10 9 1 2 omF4
run own_conic_forced.txt swarm/X84/review/c2/own_conic.py 2 3 4 6 1 2 general
run own_conic_p4_3_3_4.txt swarm/X84/review/c2/own_conic.py 12 9 16 15 1 2 general
run own_conic_p4_3_3_4_K0.txt swarm/X84/review/c2/own_conic.py 12 9 16 19 1 2 Kzero
run own_conic_p7_4_m1.txt swarm/X84/review/c2/own_conic.py 4 4 7 12 1 2 general
run own_conic_p7_4_m1_K0.txt swarm/X84/review/c2/own_conic.py 4 4 7 12 1 2 Kzero
# the lane's script one order further, with both row generators
run rerun_split85_review.txt swarm/X84/conic_split.py review 8 5
run rerun_split85_lane.txt swarm/X84/conic_split.py lane 8 5
