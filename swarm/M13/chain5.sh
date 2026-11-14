#!/usr/bin/env bash
# chain 5 (= chain 4 with a stricter W075 stall test): W075 until stall -> K=400 continuation at rho_max .075 -> CLEAN start at rho_max .15 from the Neumann
#          (precise-QA vacuum) field, K=200 -> W0375 (K=200, NSTEP 512, from the W075 end)
cd "$(dirname "$0")/../.."
swarm/M13/stallwait.sh swarm/M13/bz3_QA_W075.txt _W075 4 1 30 > swarm/M13/chain5.txt 2>&1
cp swarm/M13/bz3_precise_QA_K200_W075.npz swarm/M13/W075_end.npz
(BZ_RMAX=0.3 BZ_NSTEP=256 SW_TIMEOUT=7200 SW_MEM_GB=6 swarm/sw run M13 swarm/M13/boz3.py precise_QA swarm/M13/neu_precise_QA_40x26_o0.18.npz swarm/M13/W075_end.npz 400 0.0125,0.025,0.0375,0.05,0.0625,0.075 30 0 0 10 _W075K4 > swarm/M13/bz3_QA_W075K4.txt 2>&1 &)
sleep 120
swarm/M13/stallwait.sh swarm/M13/bz3_QA_W075K4.txt _W075K4 3 1.5 10 >> swarm/M13/chain5.txt 2>&1
(BZ_NSTEP=192 SW_TIMEOUT=14400 SW_MEM_GB=6 swarm/sw run M13 swarm/M13/boz3.py precise_QA swarm/M13/neu_precise_QA_40x26_o0.18.npz swarm/M13/neu_precise_QA_40x26_o0.18.npz 200 0.025,0.05,0.075,0.1,0.125,0.15 30 0 0 80 _C15 > swarm/M13/bz3_QA_C15.txt 2>&1 &)
sleep 120
swarm/M13/stallwait.sh swarm/M13/bz3_QA_C15.txt _C15 4 1 80 >> swarm/M13/chain5.txt 2>&1
BZ_RMAX=0.3 BZ_NSTEP=512 SW_TIMEOUT=10800 SW_MEM_GB=6 swarm/sw run M13 swarm/M13/boz3.py precise_QA swarm/M13/neu_precise_QA_40x26_o0.18.npz swarm/M13/W075_end.npz 200 0.00625,0.0125,0.01875,0.025,0.03125,0.0375 30 0 0 40 _W0375 > swarm/M13/bz3_QA_W0375.txt 2>&1
