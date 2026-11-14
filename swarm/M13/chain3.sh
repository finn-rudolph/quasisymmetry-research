#!/usr/bin/env bash
# chain 3: W075 until stall -> K=400 continuation at rho_max .075 -> K=400 continuation at .15 (from W15b end)
#          -> W0375 (K=200, NSTEP 512, from the W075 end)
cd "$(dirname "$0")/../.."
swarm/M13/stallwait.sh swarm/M13/bz3_QA_W075.txt _W075 3 1.5 12 > swarm/M13/chain3.txt 2>&1
cp swarm/M13/bz3_precise_QA_K200_W075.npz swarm/M13/W075_end.npz
(BZ_RMAX=0.3 BZ_NSTEP=256 SW_TIMEOUT=7200 SW_MEM_GB=6 swarm/sw run M13 swarm/M13/boz3.py precise_QA swarm/M13/neu_precise_QA_40x26_o0.18.npz swarm/M13/W075_end.npz 400 0.0125,0.025,0.0375,0.05,0.0625,0.075 30 0 0 10 _W075K4 > swarm/M13/bz3_QA_W075K4.txt 2>&1 &)
sleep 120
swarm/M13/stallwait.sh swarm/M13/bz3_QA_W075K4.txt _W075K4 3 1.5 10 >> swarm/M13/chain3.txt 2>&1
(BZ_NSTEP=192 SW_TIMEOUT=7200 SW_MEM_GB=6 swarm/sw run M13 swarm/M13/boz3.py precise_QA swarm/M13/neu_precise_QA_40x26_o0.18.npz swarm/M13/W15b_end.npz 400 0.025,0.05,0.075,0.1,0.125,0.15 30 0 0 10 _W15K4 > swarm/M13/bz3_QA_W15K4.txt 2>&1 &)
sleep 120
swarm/M13/stallwait.sh swarm/M13/bz3_QA_W15K4.txt _W15K4 3 1.5 10 >> swarm/M13/chain3.txt 2>&1
BZ_RMAX=0.3 BZ_NSTEP=512 SW_TIMEOUT=10800 SW_MEM_GB=6 swarm/sw run M13 swarm/M13/boz3.py precise_QA swarm/M13/neu_precise_QA_40x26_o0.18.npz swarm/M13/W075_end.npz 200 0.00625,0.0125,0.01875,0.025,0.03125,0.0375 30 0 0 40 _W0375 > swarm/M13/bz3_QA_W0375.txt 2>&1
