#!/usr/bin/env bash
# Boozer-breaking optimisation of exact vacuum fields from the precise-QA boundary field: K scan (lines .2,.35,.5)
cd "$(dirname "$0")/../.."
N=swarm/L1/neu_precise_QA_40x26_o0.18.npz
for K in 200 400; do SW_MEM_GB=5 swarm/sw run L1 swarm/L1/boz_opt.py precise_QA $N $K 0.2,0.35,0.5 30 "1e-1,1e-2,1e-3" 3 > swarm/L1/boz_QA_K$K.txt 2>&1; done
