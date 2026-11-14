#!/usr/bin/env bash
# QH (axis-relative lines, boz3) after the QA run B2 ends
cd "$(dirname "$0")/../.."
while pgrep -f "^/home/d92/Code/mhd/.venv/bin/python swarm/M5/boz3.py precise_QA .* _B2$" >/dev/null; do sleep 10; done
BZ_MAXSTEP=3e-3 SW_TIMEOUT=10800 SW_MEM_GB=5 swarm/sw run M5 swarm/M5/boz3.py precise_QH swarm/M5/neu_precise_QH_48x24_o0.12.npz swarm/M5/neu_precise_QH_48x24_o0.12.npz 200 0.05,0.1,0.2,0.3,0.4,0.5 20 1 0 40 _H1 > swarm/M5/bz3_QH_H1.txt 2>&1
