#!/usr/bin/env bash
# resolution trend of the Boozer-breaking floor in s<=.3 (QA): K=100 and K=400, same settings as scan6 _in
cd "$(dirname "$0")/../.."
while pgrep -f "swarm/L1/scan6.sh" >/dev/null; do sleep 20; done
N=swarm/L1/neu_precise_QA_40x26_o0.18.npz
export BOZ_MU0=1e-5
for K in 100 400; do SW_MEM_GB=5 swarm/sw run L1 swarm/L1/boz_opt.py precise_QA $N $K 0.1,0.2,0.3 30 "1e-3" 8 "0" "_in" > swarm/L1/boz_QA_K${K}_in.txt 2>&1; done
