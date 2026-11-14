#!/bin/bash
# M7 driver 1: controls (S_3) and tests (S_4 general, S_4 planar) vs Fourier resolution M, LM from embedded starts.
cd /home/d92/Code/mhd
export M7_METH=lm SW_MEM_GB=6 M7_JIT=1 SW_TIMEOUT=3000
run() { echo "=== $*"; swarm/sw run M7 swarm/M7/per_solve.py "$@" 2>&1 | grep -v Warn | grep -E "N=|nfev|phi|s1=|sv:"; }
D=swarm/M7
# planar S_3 control vs M
M7_TAG=_c run 3 12 1 2 $D/sol_N3_M8_p1_s2.npz 3000
M7_TAG=_c run 3 16 1 2 $D/sol_c_N3_M12_p1_s2.npz 3000
# general S_4 (count -1) from the embedded planar S_3 solution
M7_TAG=_t run 4 8 0 2 $D/sol_N3_M8_p0_s2.npz 3000
# planar S_4 (count 0)
M7_TAG=_t run 4 8 1 2 $D/sol_N3_M8_p1_s2.npz 3000
M7_TAG=_t run 4 12 0 2 $D/sol_t_N4_M8_p0_s2.npz 3000
M7_TAG=_t run 4 12 1 2 $D/sol_t_N4_M8_p1_s2.npz 3000
M7_TAG=_t run 4 16 0 2 $D/sol_t_N4_M12_p0_s2.npz 3000
M7_TAG=_t run 4 16 1 2 $D/sol_t_N4_M12_p1_s2.npz 3000
