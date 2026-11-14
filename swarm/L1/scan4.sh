#!/usr/bin/env bash
# radius scan of the Boozer-breaking floor, K=200, anchor lam 1e-2 (not binding)
cd "$(dirname "$0")/../.."
N=swarm/L1/neu_precise_QA_40x26_o0.18.npz
while pgrep -f "boz_opt.py precise_QA swarm/L1/neu_precise_QA_40x26_o0.18.npz 200 0.2,0.35" >/dev/null; do sleep 10; done
SW_MEM_GB=5 swarm/sw run L1 swarm/L1/boz_opt.py precise_QA $N 200 0.1,0.2,0.3 30 "1e-2" 4 "0" "_in" > swarm/L1/boz_QA_K200_in.txt 2>&1
SW_MEM_GB=5 swarm/sw run L1 swarm/L1/boz_opt.py precise_QA $N 200 0.3,0.55,0.8 30 "1e-2" 4 "0" "_out" > swarm/L1/boz_QA_K200_out.txt 2>&1
