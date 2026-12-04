#!/usr/bin/env bash
# Rerun every cited critical-stratum command on the archive copy; compare with the committed transcripts.
# Usage (from repo root): swarm/X78/review/cont/critical/rerun.sh
W=${W:?set W to a git-archive copy of HEAD}
OUT=swarm/X78/review/cont/critical/rerun
cd "${REPO:?set REPO to the repository root}"
run() { # name, script, args...
  local name=$1; shift; local script=$1; shift
  local s=$(date +%s.%N)
  env PYTHONPATH=$W SW_CORES=14 SW_MEM_GB=1 SW_TIMEOUT=900 swarm/sw run X78 $W/swarm/X78/$script "$@" > $OUT/$name.out 2>&1
  local rc=$?
  local e=$(date +%s.%N)
  printf "%s\t%s %s\trc=%s\t%.1f s\n" "$name" "$script" "$*" "$rc" "$(echo "$e - $s" | bc)" >> $OUT/TIMES.txt
}
: > $OUT/TIMES.txt
run curve critical_curve_certificate.py
run double critical_double.py
run diagonal critical_diagonal.py
run first_axial critical_syzygy.py axial
run first_reflected critical_syzygy.py reflected
run first_axial_six critical_syzygy.py axial --six
run axis_psi critical_axis_psi.py
run psi critical_psi.py --depth 2
run psi_diag critical_psi_syz.py --branch diagonal
run psi_axial critical_psi_syz.py --branch axial
run psi_refl critical_psi_syz.py --branch reflected --identity
run psi_generic critical_psi_syz.py --branch generic
run axis_cert critical_axis_certificate.py
run axis_linear critical_axis_linear.py axial --degree 2 --export-witness
run second critical_second.py
run normal1 critical_normal.py 1 --order 1
run normal4 critical_normal.py 4
run normal2six critical_normal.py 2 --six
run ideal critical_ideal.py
run ideal6 critical_ideal.py --six
echo DONE >> $OUT/TIMES.txt
