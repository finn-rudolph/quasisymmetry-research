#!/usr/bin/env bash
# referee rerun chain for M309 (copies with paths redirected to scratch/M309_ref)
cd "$(git rev-parse --show-toplevel)"
R=swarm/M309/review/rerun
L=$R/logs; mkdir -p $L
run() { name=$1; to=$2; shift 2; t0=$(date +%s); SW_CORES=6-7 SW_TIMEOUT=$to "$@" > $L/$name.txt 2> $L/$name.err; st=$?; echo "$name status=$st time=$(( $(date +%s)-t0 ))s" >> $L/times.log; }
run radial 900 swarm/sw run M309 $R/radial.py
run rows 900 swarm/sw run M309 $R/rows.py
run solve 1800 swarm/sw run M309 $R/solve.py
run gauge 900 swarm/sw run M309 $R/gauge.py
run gs3 1800 swarm/sw run M309 $R/gs3.py
run radial8 900 swarm/sw run M309 $R/radial8.py
run rows8 900 swarm/sw run M309 $R/rows8.py
run solve8 2400 swarm/sw run M309 $R/solve8.py
run gs5f_1 900 swarm/sw run M309 $R/gs5f.py 3/7 -2/5 5/11 -1/3 2/9
run rows_b5fun 900 swarm/sw run M309 $R/rows_b5fun.py
run oq3 900 swarm/sw run M309 $R/oq3.py
echo DONE >> $L/times.log
