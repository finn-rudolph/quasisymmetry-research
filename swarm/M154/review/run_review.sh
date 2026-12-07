#!/bin/sh
# Referee's own checks for M154 (from the repository root).  About 2 min in all.  Transcripts: swarm/M154/review/*.txt
set -e
R=swarm/M154/review
run() { out=$1; shift; SW_TIMEOUT=1800 SW_CORES=0-5 SW_MEM_GB=3 swarm/sw run M154 "$@" > $R/$out 2>&1; echo "$out done"; }
run reng_selftest.txt $R/reng.py
run layers_h.txt $R/layers.py 6 E1,E2,R0,R1,R2,R3,R4,R5,R6,R7
run subwall_own.txt $R/subwall_own.py           # writes scratch/M154review/subwall_forms.pkl
run subwall_own2.txt $R/subwall_own2.py
run wall_faces_own.txt $R/wall_faces_own.py 0    # writes scratch/M154review/wall_faces_h0.pkl
run wall_reduce_own.txt $R/wall_reduce_own.py    # writes scratch/M154review/wall_reduced_h0.pkl
run wall_elim_F.txt $R/wall_elim_own.py F
run wall_elim_G.txt $R/wall_elim_own.py G
run wall_elim_const.txt $R/wall_elim_own.py const
run wall_special_own.txt $R/wall_special_own.py
run wall_strata_own.txt $R/wall_strata_own.py
run wall_transverse_43_p2.txt $R/wall_transverse_own.py 4/3 2
run wall_transverse_43_m2.txt $R/wall_transverse_own.py 4/3 -2
run wall_transverse_4_p2.txt $R/wall_transverse_own.py 4 2
run wall_transverse_4_m2.txt $R/wall_transverse_own.py 4 -2
run compare_firsttest.txt $R/compare_firsttest.py
