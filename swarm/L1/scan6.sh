#!/usr/bin/env bash
# QA radius scan with weak LM damping (BOZ_MU0=1e-5), then the QH pipeline
cd "$(dirname "$0")/../.."
N=swarm/L1/neu_precise_QA_40x26_o0.18.npz
export BOZ_MU0=1e-5
SW_MEM_GB=5 swarm/sw run L1 swarm/L1/boz_opt.py precise_QA $N 200 0.1,0.2,0.3 30 "1e-3" 8 "0" "_in" > swarm/L1/boz_QA_K200_in.txt 2>&1
SW_MEM_GB=5 swarm/sw run L1 swarm/L1/boz_opt.py precise_QA $N 200 0.2,0.35,0.5 30 "1e-3" 8 "0" "_mid" > swarm/L1/boz_QA_K200_mid.txt 2>&1
SW_MEM_GB=5 swarm/sw run L1 swarm/L1/boz_opt.py precise_QA $N 200 0.3,0.55,0.8 30 "1e-3" 8 "0" "_out" > swarm/L1/boz_QA_K200_out.txt 2>&1
SW_MEM_GB=5 swarm/sw run L1 swarm/L1/neumann.py precise_QH 0.12 32,16 40,20 48,24 > swarm/L1/neu_QH.txt 2>&1
Q=swarm/L1/neu_precise_QH_48x24_o0.12.npz
swarm/sw run L1 swarm/L1/fl_spectrum.py precise_QH $Q 0.2,0.5,0.8 60 9 > swarm/L1/spec_QH_start.txt 2>&1
NH=$(grep -o "helicity n=-\?[0-9]" swarm/L1/spec_QH_start.txt | head -1 | sed 's/helicity n=//')
echo "nhel $NH" >> swarm/L1/spec_QH_start.txt
SW_MEM_GB=5 swarm/sw run L1 swarm/L1/boz_opt.py precise_QH $Q 200 0.2,0.35,0.5 30 "1e-3" 8 "$NH" "_mid" > swarm/L1/boz_QH_K200_mid.txt 2>&1
