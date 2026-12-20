#!/usr/bin/env bash
# Referee reruns of M293 (sequential; one heavy process at a time).
cd "$(git rev-parse --show-toplevel)"
export SW_MEM_GB=3 PYTHONDONTWRITEBYTECODE=1
R=swarm/M293/review
t() { local name=$1; shift; local t0=$(date +%s); "$@" > $R/$name.txt 2>&1; echo "EXIT $? $(( $(date +%s)-t0 )) s" >> $R/$name.txt; }
t rerun_elim_1_3   swarm/sw run M293 swarm/M293/elim.py 1/3 6 keep=M3,M4,M5,B5,M6,B6
t rerun_batch_new  swarm/sw run M293 swarm/M293/batch.py 2 7/5 -9/4 11/3
t rerun_quarter    swarm/sw run M293 swarm/M293/loc2.py -1/4 6 den=2
t rerun_reality    swarm/sw run M293 swarm/M293/reality.py
t rerun_cplx       swarm/sw run M293 swarm/M293/cplx.py 1/3 1/2 6 0
t rerun_cplx_new   swarm/sw run M293 swarm/M293/cplx.py 2/5 3/7 6 0
t rerun_bounded    swarm/sw run M293 swarm/M293/bounded_small.py 3
t rerun_p34_4      swarm/sw run M293 swarm/M293/partner34.py 4 0,1 300
