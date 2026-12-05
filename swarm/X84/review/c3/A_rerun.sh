#!/usr/bin/env bash
# Rerun the lane's intermediate-node certificates (fork A of REVIEW_3); outputs A_rerun_<name>.txt, diff vs lane transcript.
cd "$(dirname "$0")/../../../.." || exit 1
OUT=swarm/X84/review/c3
LOG=$OUT/A_rerun_log.txt
: > $LOG
run() {  # expected-transcript script args...
  local exp=$1; shift
  local tag=$(basename "$exp" .txt)
  local t0=$(date +%s)
  env SW_CORES=2-3 SW_MEM_GB=1 SW_TIMEOUT=1800 swarm/sw run X84 swarm/X84/"$@" > $OUT/A_rerun_$tag.txt 2>&1
  local st=$? t1=$(date +%s)
  if cmp -s $OUT/A_rerun_$tag.txt swarm/X84/$exp; then res=IDENTICAL; else res=DIFFERENT; fi
  echo "$* -> $exp: status $st, $((t1-t0)) s, $res" >> $LOG
}
run affine_vanish_review.txt affine_vanish.py review
run affine_vanish_lane.txt affine_vanish.py lane
run critical_graph_review.txt critical_graph.py review
run critical_mixed.txt critical_mixed.py critical_graph_review.txt
run critical_jets_review.txt critical_jets.py review
run critical_elim_review.txt critical_elim.py review
run critical_transverse_review.txt critical_transverse.py review 3
run critical_augmented_review.txt critical_augmented.py review
run critical_augmented_lane.txt critical_augmented.py lane
run critical_singular_forcing.txt critical_singular_forcing.py critical_graph_review.txt
run critical_coeff.txt critical_coeff.py
run critical_second_factor.txt critical_second_factor.py review
run critical_half_four.txt critical_half_four.py review
run critical_four_rate.txt critical_four_rate.py review
run equal_base_review.txt equal_base.py review
run equal_base_lane.txt equal_base.py lane
run intermediate_second.txt intermediate_second.py
run critical_rows_audit.txt critical_rows_audit.py
run critical_equal_review.txt critical_equal.py review
run critical_equal_bounded_review.txt critical_equal_bounded.py review
run half_rates.txt half_rates.py review
run half_radial_quick_review.txt half_radial_quick.py review
run half_rate_curve_review.txt half_rate_curve.py review
run half_minor_exception.txt half_minor_exception.py
run critical_half_fast_review.txt critical_half_fast.py review
run critical_refine_review.txt critical_refine.py review
echo done >> $LOG
