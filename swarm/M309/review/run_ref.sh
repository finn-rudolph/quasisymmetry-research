#!/usr/bin/env bash
# referee's own chain for M309 (after review/rerun/run_chain.sh has written scratch/M309_ref/ from the lane's copies)
cd "$(git rev-parse --show-toplevel)"
R=swarm/M309/review
run() { name=$1; to=$2; shift 2; t0=$(date +%s); SW_CORES=6-7 SW_TIMEOUT=$to swarm/sw run M309 "$@" > $R/$name.txt 2>&1; echo "$name status=$? time=$(( $(date +%s)-t0 ))s" >> $R/times_ref.log; }
: > $R/times_ref.log
run ref_rows_7 900 $R/ref_rows.py 7
run ref_rows_8 900 $R/ref_rows.py 8
run ref_compare 1800 $R/ref_compare.py
run ref_solve_7 1800 $R/ref_solve.py 7
run ref_solve_8 3000 $R/ref_solve.py 8
run ref_gs 900 $R/ref_gs.py
run ref_gs6 900 $R/ref_gs6.py
run ref_cmp_gs 900 $R/ref_cmp_gs.py
run ref_cmp_gs6 900 $R/ref_cmp_gs6.py
run ref_gauge 1800 $R/ref_gauge.py
run ref_induction 900 $R/ref_induction.py
run ref_reads 900 $R/ref_reads.py
echo DONE >> $R/times_ref.log
