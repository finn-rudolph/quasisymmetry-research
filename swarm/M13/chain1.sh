#!/usr/bin/env bash
# chain 1: W15b until stall, then W075 (warm start from the W15b end, lines rho = .0125..075, NSTEP 256)
cd "$(dirname "$0")/../.."
swarm/M13/stallwait.sh swarm/M13/bz3_QA_W15b.txt _W15b 4 2 15 > swarm/M13/chain1.txt 2>&1
cp swarm/M13/bz3_precise_QA_K200_W15b.npz swarm/M13/start_W075.npz
BZ_NSTEP=256 SW_TIMEOUT=10800 SW_MEM_GB=6 swarm/sw run M13 swarm/M13/boz3.py precise_QA swarm/M13/neu_precise_QA_40x26_o0.18.npz swarm/M13/start_W075.npz 200 0.0125,0.025,0.0375,0.05,0.0625,0.075 30 0 0 60 _W075 > swarm/M13/bz3_QA_W075.txt 2>&1
