#!/usr/bin/env bash
# Fork A, REVIEW_3: equal-rate reruns and the Singular second GB engine; appends to A_rerun_log.txt
cd "$(dirname "$0")/../../../.." || exit 1
OUT=swarm/X84/review/c3
LOG=$OUT/A_rerun_log.txt
run() {
  local exp=$1; shift
  local tag=$(basename "$exp" .txt)
  local t0=$(date +%s)
  env SW_CORES=2-3 SW_MEM_GB=1 SW_TIMEOUT=1800 swarm/sw run X84 swarm/X84/"$@" > $OUT/A_rerun_$tag.txt 2>&1
  local st=$? t1=$(date +%s)
  if cmp -s $OUT/A_rerun_$tag.txt swarm/X84/$exp; then res=IDENTICAL; else res=DIFFERENT; fi
  echo "$* -> $exp: status $st, $((t1-t0)) s, $res" >> $LOG
}
run critical_equal_angular_review.txt critical_equal_bounded.py review angular
run critical_equal_project_review.txt critical_equal_bounded.py review project
run critical_equal_deep_review.txt critical_equal_bounded.py review deep
run critical_equal_double_review.txt critical_equal_bounded.py review double
run critical_equal_dense_review.txt critical_equal_dense.py review
run critical_equal_bounded_lane.txt critical_equal_bounded.py lane
for w in refine second half; do
  t0=$(date +%s)
  env SW_CORES=2-3 SW_MEM_GB=1 SW_TIMEOUT=2400 swarm/sw run X84 swarm/X84/review/c3/A_gb_singular.py $w > $OUT/A_gb_singular_$w.txt 2>&1
  echo "A_gb_singular.py $w: status $?, $(( $(date +%s)-t0 )) s" >> $LOG
done
echo done2 >> $LOG
