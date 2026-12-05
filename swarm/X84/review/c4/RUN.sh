#!/usr/bin/env bash
# REVIEW_3 addendum (fourth referee of X84): the ratios F/(VL) = -1/3 and 1. From the repository root:
#   bash swarm/X84/review/c4/RUN.sh        (cores 8-11, 3 GB; about 2 min in all)
cd "$(dirname "$0")/../../../.." || exit 1
run() { out=$1; shift; s=$(date +%s); env SW_CORES=${SW_CORES:-8-11} SW_MEM_GB=3 SW_TIMEOUT=1800 swarm/sw run X84 swarm/X84/review/c4/D_exc.py "$@" > "swarm/X84/review/c4/$out" 2>&1; echo "$out status $? $(( $(date +%s) - s )) s: D_exc.py $*"; }
run m13_4_3.txt            m13 3 2 4 12
run m13_4_3_K_o73.txt      m13 3 2 4 13 o=7/3 Kfree seed=7
run m13_4_3_pt2.txt        m13 3 2 4 12 pt2
run m13_3_2.txt            m13 4 3 6 20
run m13_8_5.txt            m13 5 4 8 28
run m13_6_5_q1.txt         m13 5 3 6 9 qw=1
run m13_6_5_q1_K_o73.txt   m13 5 3 6 9 qw=1 o=7/3 Kfree seed=7
run meet_4_3_w4.txt        meet 3 2 4 8 w4sym
run meet_4_3_w4_pt2.txt    meet 3 2 4 8 w4sym pt2
run meet_3_2_w4.txt        meet 4 3 6 13 w4sym
run meet_4_3_K.txt         meet 3 2 4 8 Kfree
run meet_4_3_K_o73.txt     meet 3 2 4 8 Kfree seed=7 o=7/3
run meet_4_3.txt           meet 3 2 4 8
# higher orders: more powers of mu (the identities in f) and of n
run m13_4_3_o15.txt        m13 3 2 4 15
run meet_4_3_w4_o11.txt    meet 3 2 4 11 w4sym
# reflected orientation (stationary position d)
run m13_4_3_refl.txt       m13 3 2 4 12 reflect
run meet_4_3_w4_refl.txt   meet 3 2 4 8 w4sym reflect
