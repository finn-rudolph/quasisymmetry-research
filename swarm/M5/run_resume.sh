#!/usr/bin/env bash
# resume after the orchestrator restart: quadsub at the K=400 stall point, then the QH run H1
cd "$(dirname "$0")/../.."
SW_TIMEOUT=3600 SW_MEM_GB=6 swarm/sw run M5 swarm/M5/quadsub.py precise_QA swarm/M5/neu_precise_QA_40x26_o0.18.npz swarm/M5/bz3_precise_QA_K400_K4.npz 400 0.05,0.1,0.15,0.2,0.25,0.3 30 0 10 1e-3 > swarm/M5/quadsub_K4.txt 2>&1
BZ_MAXSTEP=3e-3 SW_TIMEOUT=10800 SW_MEM_GB=5 swarm/sw run M5 swarm/M5/boz3.py precise_QH swarm/M5/neu_precise_QH_48x24_o0.12.npz swarm/M5/neu_precise_QH_48x24_o0.12.npz 200 0.05,0.1,0.2,0.3,0.4,0.5 20 1 0 40 _H1 > swarm/M5/bz3_QH_H1.txt 2>&1
