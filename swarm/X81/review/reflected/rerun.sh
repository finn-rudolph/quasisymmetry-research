#!/bin/bash
# Referee reruns of X81's rational certificates and two-prime local runs (core 14, 1 GB each, sequential).
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
R=swarm/X81/review/reflected
run() { # name, args...
  local name=$1; shift
  local t0=$(date +%s.%N)
  SW_CORES=14 SW_MEM_GB=1 SW_TIMEOUT=1800 swarm/sw run X81 "$@" > $R/rerun_$name.txt 2>&1
  local rc=$?
  local t1=$(date +%s.%N)
  printf '%-28s rc=%s  %.1f s  :: %s\n' "$name" "$rc" "$(echo "$t1 - $t0" | bc)" "$*" >> $R/rerun_summary.txt
}
: > $R/rerun_summary.txt
run even_rot_q          swarm/X81/even_rotation.py
for e in 1 1/3 1/5 1/7; do run even_rot_${e/\//_} swarm/X81/even_rotation.py --n 10 --ell $e; done
run pure_res_q          swarm/X81/pure_resultant.py --count 6
run pure_axis_q         swarm/X81/aligned_pure.py axis 7 --solve
run diag_axis_res_q     swarm/X81/diagonal_exact.py axis
run diag_round_q        swarm/X81/diagonal_exact.py axis --ell 1
run diag_third_q        swarm/X81/diagonal_exact.py axis --ell 1/3
run diag_tilt_res_q     swarm/X81/diagonal_exact.py tilt
run diag_equal_tilt_q   swarm/X81/diagonal_exact.py tilt --ell 1
run ref_proj_q          swarm/X81/reflect_project.py generic
run ref_res_q           swarm/X81/reflect_project.py resonant
run odd_res_q           swarm/X81/odd_exact.py
run even_shear_fibres_q swarm/X81/polar_exact.py shear
run even_diag_generic_q swarm/X81/polar_exact.py diag
run odd_spec_generic_q  swarm/X81/odd_project.py --generic
A=/tmp/claude-1000/s/095860134357/scratchpad/regen/head/swarm/X81
for p in 40009 40031; do
  run reflect_$p        $A/reflect_solve.py --map=-1,0,-1,1,-1,-2,0,-2 --weight 4 --run --prime $p
  run diag_full_$p      $A/box_solve.py --pure diag --n 8 --opt --run --prime $p
  for e in 1 1/3 1/5; do run diag_${e/\//_}_$p $A/box_solve.py --pure diag --n 8 --opt --run --prime $p --ell $e; done
  run shear_pure_$p     $A/even_exp_pure.py shear --n 7 --prime $p --solve
  run odd_spec_$p       $A/odd_project.py --prime $p --solve
done
echo DONE >> $R/rerun_summary.txt
