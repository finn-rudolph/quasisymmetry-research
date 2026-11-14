#!/bin/bash
# M7 driver 2: uneliminated periodic tower, floors vs Fourier resolution M (controls S_3, tests S_4/S_5).
cd /home/d92/Code/mhd
export M7_METH=lm SW_MEM_GB=6 SW_TIMEOUT=3600
run() { echo "=== $*"; swarm/sw run M7 swarm/M7/unel_solve.py "$@" 2>&1 | grep -v Warn | grep -E "N=|nfev|b1|largest|Error"; }
D=swarm/M7
M7_TAG=_c run 3 8 1 $D/sol_N3_M8_p1_s2.npz 2000
M7_TAG=_c run 3 12 1 U:$D/u_c_N3_M8_p1.npz 2000
M7_TAG=_c run 4 8 0 U:$D/u_c_N3_M8_p1.npz 2000
M7_TAG=_c run 4 8 1 U:$D/u_c_N3_M8_p1.npz 2000
M7_TAG=_c run 3 16 1 U:$D/u_c_N3_M12_p1.npz 2000
M7_TAG=_c run 4 12 0 U:$D/u_c_N4_M8_p0.npz 2000
M7_TAG=_c run 4 12 1 U:$D/u_c_N4_M8_p1.npz 2000
M7_TAG=_c run 5 8 1 U:$D/u_c_N4_M8_p1.npz 2000
M7_TAG=_c run 4 16 0 U:$D/u_c_N4_M12_p0.npz 1500
M7_TAG=_c run 4 16 1 U:$D/u_c_N4_M12_p1.npz 1500
