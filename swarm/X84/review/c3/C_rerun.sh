#!/usr/bin/env bash
# fork C: rerun the lane's p>=2 / angular scripts; outputs C_rerun_<name>.txt, times in C_rerun_times.txt
cd "$(dirname "$0")/../../../.." || exit 1
D=swarm/X84/review/c3
run() { local out=$1; shift; local t0=$(date +%s); env SW_CORES=6-7 SW_MEM_GB=1 SW_TIMEOUT=1800 swarm/sw run X84 "$@" > $D/C_rerun_$out.txt 2>&1; echo "$out rc=$? $(( $(date +%s)-t0 ))s : $*" >> $D/C_rerun_times.txt; }
: > $D/C_rerun_times.txt
run angular_infinity swarm/X84/angular_infinity.py review
run angular_edges swarm/X84/angular_edges.py review
run angular_rank swarm/X84/angular_rank.py review
run tie_angles swarm/X84/tie_angles.py review 5
for m in four_a four_ea four_e four_la four_le four_triple triple; do run angular_gb_$m swarm/X84/angular_gb.py review $m 0; done
run outer_audit swarm/X84/outer_audit.py
run outer_second swarm/X84/outer_second.py
echo done >> $D/C_rerun_times.txt
