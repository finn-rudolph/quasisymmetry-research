#!/usr/bin/env bash
# Rerun the lane's certificate scripts; outputs to swarm/X84/review/rerun/<name>.txt with timings.
cd "$(dirname "$0")/../../../.."
out=swarm/X84/review/rerun
run() { # name script args...
  local name=$1; shift
  local t0=$(date +%s)
  env SW_CORES=0-7 SW_MEM_GB=2 SW_TIMEOUT=1800 swarm/sw run X84 "$@" > $out/$name.txt 2>&1
  local st=$?
  echo "$name status=$st time=$(( $(date +%s)-t0 ))s" >> $out/TIMES.txt
}
: > $out/TIMES.txt
run spin_certificate swarm/X84/spin_certificate.py
run position_constant swarm/X84/position_constant.py
run position_transverse swarm/X84/position_transverse.py
run maximal_certificate swarm/X84/maximal_certificate.py
run conic_certificate swarm/X84/conic_certificate.py
run kinematic_certificate swarm/X84/kinematic_certificate.py
run tie_models swarm/X84/tie_models.py
run affine_second_fast swarm/X84/affine_second.py fast
run threefold_position swarm/X84/threefold_position.py
run surface_diagonal swarm/X84/surface_diagonal.py
run degree_bound swarm/X84/degree_bound.py
run super_faces swarm/X84/super_faces.py
run position_samples swarm/X84/position_samples.py
echo done >> $out/TIMES.txt
