#!/usr/bin/env bash
# K scan at rho_max .5 with 600 train + 600 fresh pts per shell, more LM evaluations, anchor down to 0.01
cd "$(dirname "$0")/../.."
N=swarm/L1/neu_precise_QA_40x26_o0.18.npz
for K in 100 200 400 600; do SW_MEM_GB=5 swarm/sw run L1 swarm/L1/opt2.py precise_QA $N $K 0.5 "1e3,1e2,1e1,1,0.1,0.01" 40 600; done
