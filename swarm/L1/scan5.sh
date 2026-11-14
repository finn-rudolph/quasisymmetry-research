#!/usr/bin/env bash
# QH: exact vacuum field of the precise-QH boundary, its Boozer spectrum (helicity found), Boozer-breaking floor K=100/200
cd "$(dirname "$0")/../.."
while pgrep -f "scan4.sh" >/dev/null; do sleep 15; done
SW_MEM_GB=5 swarm/sw run L1 swarm/L1/neumann.py precise_QH 0.12 32,16 40,20 48,24 > swarm/L1/neu_QH.txt 2>&1
N=swarm/L1/neu_precise_QH_48x24_o0.12.npz
swarm/sw run L1 swarm/L1/fl_spectrum.py precise_QH $N 0.2,0.5,0.8 60 9 > swarm/L1/spec_QH_start.txt 2>&1
NH=$(grep -o "helicity n=-\?[0-9]" swarm/L1/spec_QH_start.txt | head -1 | sed 's/helicity n=//')
echo "nhel $NH" >> swarm/L1/spec_QH_start.txt
for K in 100 200; do SW_MEM_GB=5 swarm/sw run L1 swarm/L1/boz_opt.py precise_QH $N $K 0.2,0.35,0.5 30 "1e-2" 4 "$NH" > swarm/L1/boz_QH_K$K.txt 2>&1; done
