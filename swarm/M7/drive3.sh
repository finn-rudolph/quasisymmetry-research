#!/bin/bash
# M7 driver 3: order-4/5 floors with the uneliminated solver (progress lines, best point checkpointed).
cd /home/d92/Code/mhd
export M7_METH=lm SW_MEM_GB=6 SW_TIMEOUT=1500
run() { echo "=== $*"; swarm/sw run M7 swarm/M7/unel_solve.py "$@" 2>&1 | grep --line-buffered -v Warn | grep --line-buffered -E "N=|nfev|b1|largest|progress|Error"; }
D=swarm/M7
M7_TAG=_c run 4 8 1 U:$D/u_c_N4_M8_p1.npz 1200
M7_TAG=_c run 5 8 1 U:$D/u_c_N4_M8_p1.npz 1200
M7_TAG=_c run 4 6 0 U:$D/u_c_N3_M8_p1.npz 600
M7_TAG=_c run 4 12 1 U:$D/u_c_N4_M8_p1.npz 1200
M7_TAG=_c run 5 12 1 U:$D/u_c_N5_M8_p1.npz 1200
M7_TAG=_c run 4 8 0 U:$D/u_c_N4_M6_p0.npz 600
