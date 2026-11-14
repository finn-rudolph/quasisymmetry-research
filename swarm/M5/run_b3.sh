#!/usr/bin/env bash
# QA continuation B3 (from the end of B2) after the QH run H1 ends
cd "$(dirname "$0")/../.."
sleep 60
while pgrep -f "^/home/d92/Code/mhd/.venv/bin/python swarm/M5/boz3.py precise_QH" >/dev/null; do sleep 10; done
cp swarm/M5/bz3_precise_QA_K200_B2.npz swarm/M5/start_B3.npz
SW_TIMEOUT=10800 SW_MEM_GB=4 swarm/sw run M5 swarm/M5/boz3.py precise_QA swarm/M5/neu_precise_QA_40x26_o0.18.npz swarm/M5/start_B3.npz 200 0.05,0.1,0.15,0.2,0.25,0.3 30 0 0 150 _B3 > swarm/M5/bz3_QA_B3.txt 2>&1
