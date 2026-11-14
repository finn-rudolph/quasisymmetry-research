#!/usr/bin/env bash
# K scan at rho_max .5 and rho_max scan at K 200, precise QA, from the Neumann field (1040 sources)
cd "$(dirname "$0")/../.."
N=swarm/L1/neu_precise_QA_40x26_o0.18.npz
for K in 50 200 400; do SW_MEM_GB=5 swarm/sw run L1 swarm/L1/opt2.py precise_QA $N $K 0.5 "1e3,1e2,1e1,1,0.1" 30 300; done
for R in 0.3 0.7 1.0; do SW_MEM_GB=5 swarm/sw run L1 swarm/L1/opt2.py precise_QA $N 200 $R "1e3,1e2,1e1,1,0.1" 30 300; done
