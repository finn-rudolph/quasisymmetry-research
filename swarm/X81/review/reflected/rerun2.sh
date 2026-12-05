#!/bin/bash
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
R=swarm/X81/review/reflected
run() { local name=$1; shift; local t0=$(date +%s.%N)
  SW_CORES=14 SW_MEM_GB=1 SW_TIMEOUT=1800 swarm/sw run X81 "$@" > $R/rerun_$name.txt 2>&1; local rc=$?
  printf '%-28s rc=%s  %.1f s  :: %s\n' "$name" "$rc" "$(echo "$(date +%s.%N) - $t0" | bc)" "$*" >> $R/rerun_summary.txt; }
run reflect_40009 /tmp/claude-1000/s/095860134357/scratchpad/regen/head/swarm/X81/reflect_solve.py --map=-1,0,-1,1,-1,-2,0,-2 --weight 4 --run --prime 40009
D=/tmp/claude-1000/s/095860134357/scratchpad/regen/a5303ca/swarm/X81
run a5_diag_axis_res_q   $D/diagonal_exact.py axis
run a5_diag_round_q      $D/diagonal_exact.py axis --ell 1
run a5_diag_third_q      $D/diagonal_exact.py axis --ell 1/3
run a5_diag_tilt_res_q   $D/diagonal_exact.py tilt
run a5_diag_equal_tilt_q $D/diagonal_exact.py tilt --ell 1
echo DONE2 >> $R/rerun_summary.txt
