#!/usr/bin/env bash
# K=400 continuation of the stalled B2 end point (is the K=200 stall a resolution floor?), then QH H1
cd "$(dirname "$0")/../.."
while pgrep -f "^/home/d92/Code/mhd/.venv/bin/python swarm/M5/spec2.py" >/dev/null; do sleep 5; done
SW_TIMEOUT=10800 SW_MEM_GB=5 swarm/sw run M5 swarm/M5/boz3.py precise_QA swarm/M5/neu_precise_QA_40x26_o0.18.npz swarm/M5/start_K4.npz 400 0.05,0.1,0.15,0.2,0.25,0.3 30 0 0 25 _K4 > swarm/M5/bz3_QA_K4.txt 2>&1
BZ_MAXSTEP=3e-3 SW_TIMEOUT=10800 SW_MEM_GB=5 swarm/sw run M5 swarm/M5/boz3.py precise_QH swarm/M5/neu_precise_QH_48x24_o0.12.npz swarm/M5/neu_precise_QH_48x24_o0.12.npz 200 0.05,0.1,0.2,0.3,0.4,0.5 20 1 0 40 _H1 > swarm/M5/bz3_QH_H1.txt 2>&1
