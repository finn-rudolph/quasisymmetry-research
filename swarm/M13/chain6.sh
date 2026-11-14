#!/usr/bin/env bash
# chain 6: W0375 until stall (< 1% over 4 its) -> QH warm start from M5's H1 end at rho_max .125 -> QH rho_max .0625
cd "$(dirname "$0")/../.."
swarm/M13/stallwait.sh swarm/M13/bz3_QA_W0375.txt _W0375 4 1 40 > swarm/M13/chain6.txt 2>&1
cp swarm/M13/bz3_precise_QA_K200_W0375.npz swarm/M13/W0375_end.npz
(BZ_RMAX=0.3 BZ_NSTEP=192 BZ_MAXSTEP=3e-3 SW_TIMEOUT=10800 SW_MEM_GB=6 swarm/sw run M13 swarm/M13/boz3.py precise_QH swarm/M13/neu_precise_QH_48x24_o0.12.npz swarm/M13/QH_H1_end.npz 200 0.0208333,0.0416667,0.0625,0.0833333,0.1041667,0.125 20 1 0 40 _QW125 > swarm/M13/bz3_QH_W125.txt 2>&1 &)
sleep 120
swarm/M13/stallwait.sh swarm/M13/bz3_QH_W125.txt _QW125 4 1 40 >> swarm/M13/chain6.txt 2>&1
cp swarm/M13/bz3_precise_QH_K200_QW125.npz swarm/M13/QW125_end.npz
(BZ_RMAX=0.3 BZ_NSTEP=256 BZ_MAXSTEP=3e-3 SW_TIMEOUT=10800 SW_MEM_GB=6 swarm/sw run M13 swarm/M13/boz3.py precise_QH swarm/M13/neu_precise_QH_48x24_o0.12.npz swarm/M13/QW125_end.npz 200 0.0104167,0.0208333,0.03125,0.0416667,0.0520833,0.0625 20 1 0 40 _QW0625 > swarm/M13/bz3_QH_W0625.txt 2>&1 &)
sleep 120
swarm/M13/stallwait.sh swarm/M13/bz3_QH_W0625.txt _QW0625 4 1 40 >> swarm/M13/chain6.txt 2>&1
