#!/usr/bin/env bash
# Fork B (REVIEW_3): rerun the lane's speed-face scripts; outputs in review/c3/B_rerun_*.txt
cd "$(dirname "$0")/../../../.." || exit 1
O=swarm/X84/review/c3
run() { # name expected script args...
  local name=$1 exp=$2; shift 2
  local t0=$(date +%s)
  env SW_CORES=4-5 SW_MEM_GB=1 SW_TIMEOUT=1800 swarm/sw run X84 "$@" > $O/B_rerun_$name.txt 2>&1
  local st=$? t1=$(date +%s)
  if cmp -s $O/B_rerun_$name.txt swarm/X84/$exp; then r=IDENTICAL; else r=DIFFERS; fi
  echo "$name status $st $((t1-t0)) s $r ($exp)" | tee -a $O/B_TIMES.txt
}
run tie_angles tie_angles.txt swarm/X84/tie_angles.py review 5
run angular_rank angular_rank.txt swarm/X84/angular_rank.py review
run l_cubic l_cubic.txt swarm/X84/l_cubic.py review
run l_checks l_checks.txt swarm/X84/l_checks.py review
run affine_vanish_review affine_vanish_review.txt swarm/X84/affine_vanish.py review
run affine_vanish_lane affine_vanish_lane.txt swarm/X84/affine_vanish.py lane
run axial_free axial_free.txt swarm/X84/axial_free.py review
run l_interior l_interior.txt swarm/X84/l_interior.py review
run gb_four_la angular_gb_four_la.txt swarm/X84/angular_gb.py review four_la 0
run exceptional_affine exceptional_affine.txt swarm/X84/exceptional_affine.py review
run meet_forms meet_forms.txt swarm/X84/meet_forms.py review
run meet_certificate meet_certificate.txt swarm/X84/meet_certificate.py review
run normal_ratios_review normal_ratios_review.txt swarm/X84/normal_ratios.py review
run normal_ratios_lane normal_ratios_lane.txt swarm/X84/normal_ratios.py lane
run quarter quarter.txt swarm/X84/quarter.py review
run critical_graph_review critical_graph_review.txt swarm/X84/critical_graph.py review
run speed_roots speed_roots.txt swarm/X84/speed_roots.py critical_graph_review.txt
run speed_columns speed_columns.txt swarm/X84/speed_columns.py review
run speed_last_general speed_last_general.txt swarm/X84/speed_last.py 8 general
run speed_last_reflected speed_last_reflected.txt swarm/X84/speed_last.py 8 general reflect
run speed_last_lane speed_last_lane.txt swarm/X84/speed_last.py 8 general lane
