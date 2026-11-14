#!/usr/bin/env bash
# sequential queue (one heavy process at a time)
cd /home/d92/Code/mhd
R=swarm/M15/runs
run2() { local tag=$1; shift; SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw run M15 swarm/M15/cgn2.py "$@" 2>&1 | grep --line-buffered -v Warning > $R/cgn2_$tag.txt; }
run2 M2q $R/cgn_M2a.npy 11 0.5 M2q rho=0.5 its=12 tr=0.2
run2 M2f $R/cgn2_M2q.npy 11 0.5 M2f rho=0.5 free=1 its=30 tr=0.2
