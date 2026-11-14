#!/usr/bin/env bash
# is the s<=.3 QA floor (~1.3e-6) set by the anchor? continue the K=200 solution with lam 1e-4 then 1e-5
cd "$(dirname "$0")/../.."
while pgrep -f "boz_opt.py precise_QA swarm/L1/neu_precise_QA_40x26_o0.18.npz 100 0.1" >/dev/null; do sleep 15; done
N=swarm/L1/neu_precise_QA_40x26_o0.18.npz
export BOZ_MU0=1e-5 BOZ_INIT=swarm/L1/boz_precise_QA_K200_r0.3_l0.001_in.npz
SW_MEM_GB=5 swarm/sw run L1 swarm/L1/boz_opt.py precise_QA $N 200 0.1,0.2,0.3 30 "1e-4,1e-5" 4 "0" "_in2" > swarm/L1/boz_QA_K200_in2.txt 2>&1
