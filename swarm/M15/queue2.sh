#!/usr/bin/env bash
# runs after queue1 (one heavy process at a time): b1 free slice, new branches A, B, C (generation + free-slice minimisation), b2.
cd /home/d92/Code/mhd
R=swarm/M15/runs
while pgrep -f "M15/queue1.sh" > /dev/null; do sleep 30; done
run2() { local tag=$1; shift; SW_MEM_GB=4 SW_TIMEOUT=5400 swarm/sw run M15 swarm/M15/cgn2.py "$@" 2>&1 | grep --line-buffered -v Warning > $R/cgn2_$tag.txt; }
gen() { local tag=$1; shift; SW_MEM_GB=4 SW_TIMEOUT=5400 swarm/sw run M15 swarm/M15/branch15.py $tag "$@" 2>&1 | grep --line-buffered -v Warning > $R/br15_$tag.txt; }
run2 b1f swarm/M9/runs/brr_b1_N10.npy 10 1.0 b1f rho=0.3 free=1 its=25 tr=0.2
gen A 1 0.3 1.0 10 0.3
[ -f $R/br15_A_N10.npy ] && grep -q "N=10: tau=1.0000" $R/br15_A.txt && run2 Af $R/br15_A_N10.npy 10 0.3 Af rho=0.3 free=1 its=20 tr=0.2 C0=0.3 Xe0=1.0
[ -f $R/br15_b2_N10.npy ] && grep -q "N=10: tau=1.0000" $R/br15_b2.txt && run2 b2f $R/br15_b2_N10.npy 10 0.3 b2f rho=0.3 free=1 its=20 tr=0.2
gen B 2 0.7 2.0 10 0.3
[ -f $R/br15_B_N10.npy ] && grep -q "N=10: tau=1.0000" $R/br15_B.txt && run2 Bf $R/br15_B_N10.npy 10 0.3 Bf rho=0.3 free=1 its=20 tr=0.2 C0=0.7 Xe0=2.0
gen C 3 -0.5 1.0 10 0.3
[ -f $R/br15_C_N10.npy ] && grep -q "N=10: tau=1.0000" $R/br15_C.txt && run2 Cf $R/br15_C_N10.npy 10 0.3 Cf rho=0.3 free=1 its=20 tr=0.2 C0=-0.5 Xe0=1.0
echo done > $R/queue2.done
