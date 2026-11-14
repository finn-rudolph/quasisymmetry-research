#!/usr/bin/env bash
# long pure-GN continuations, aggressive trust region (one heavy process at a time)
cd /home/d92/Code/mhd
R=swarm/M15/runs
run2() { local tag=$1; shift; SW_MEM_GB=4 SW_TIMEOUT=7200 swarm/sw run M15 swarm/M15/cgn2.py "$@" 2>&1 | grep --line-buffered -v Warning > $R/cgn2_$tag.txt; }
run2 b1h $R/cgn2_b1g.npy 11 0.3 b1h rho=0.3 free=1 freein=1 its=30 tr=0.2 qn=0
run2 Bh $R/cgn2_Bf.npy 11 0.3 Bh rho=0.3 free=1 freein=1 its=30 tr=0.2 qn=0
run2 Ah $R/cgn2_Af2.npy 11 0.3 Ah rho=0.3 free=1 freein=1 its=30 tr=0.2 qn=0
run2 b2h $R/cgn2_b2f.npy 11 0.3 b2h rho=0.3 free=1 freein=1 its=30 tr=0.2 qn=0
run2 Ch $R/cgn2_Cf.npy 11 0.3 Ch rho=0.3 free=1 freein=1 its=30 tr=0.2 qn=0
run2 M2h $R/cgn2_M2f.npy 11 0.5 M2h rho=0.5 free=1 freein=1 its=30 tr=0.2 qn=0
echo done > $R/queue4.done
