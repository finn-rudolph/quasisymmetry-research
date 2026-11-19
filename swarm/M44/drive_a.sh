#!/bin/bash
# M44 driver A: planar S4 at M=12 from M7's checkpoint: constants fixed (as M7), then freed; planar S3 control.
cd /home/d92/Code/mhd
export MALLOC_ARENA_MAX=2 M44_SV=1 SW_TIMEOUT=3000
R=swarm/M44/runs
run() { echo "=== FIX='$M44_FIX' $*"; swarm/sw run M44 swarm/M44/gn.py "$@" 2>&1 | grep --line-buffered -v Warn | awk 'NR<=3 || /final|constants|singular|worst|phi|converged|stop/ || (NR%10==0) {print substr($0,1,900); fflush()}'; }
M44_FIX="j1,s1" run 4 12 1 $R/a_N4_M12_p1_fix.npz $R/a_N4_M12_p1_fix.npz 150
M44_FIX="s1" run 4 12 1 $R/a_N4_M12_p1_fix.npz $R/a_N4_M12_p1_s1.npz 150
M44_FIX="" run 4 12 1 $R/a_N4_M12_p1_s1.npz $R/a_N4_M12_p1_free.npz 150
M44_FIX="j1,s1" run 3 12 1 $R/u_c_N3_M12_p1.npz $R/a_N3_M12_p1_fix.npz 60
