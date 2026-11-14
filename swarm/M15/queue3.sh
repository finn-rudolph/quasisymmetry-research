#!/usr/bin/env bash
# continuations of the free-slice minimisations that were still decreasing (one heavy process at a time)
cd /home/d92/Code/mhd
R=swarm/M15/runs
run2() { local tag=$1; shift; SW_MEM_GB=4 SW_TIMEOUT=7200 swarm/sw run M15 swarm/M15/cgn2.py "$@" 2>&1 | grep --line-buffered -v Warning > $R/cgn2_$tag.txt; }
run2 Af2 $R/cgn2_Af.npy 11 0.3 Af2 rho=0.3 free=1 freein=1 its=40 tr=0.1
run2 b2f2 $R/cgn2_b2f.npy 11 0.3 b2f2 rho=0.3 free=1 freein=1 its=40 tr=0.1
run2 Cf2 $R/cgn2_Cf.npy 11 0.3 Cf2 rho=0.3 free=1 freein=1 its=30 tr=0.1
run2 M2f2 $R/cgn2_M2f.npy 11 0.5 M2f2 rho=0.5 free=1 freein=1 its=20 tr=0.1
echo done > $R/queue3.done
