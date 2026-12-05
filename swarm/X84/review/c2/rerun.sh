#!/usr/bin/env bash
# Reruns of the continuation's scripts (referee, 5 Dec). From the repository root.
cd "$(dirname "$0")/../../../.."
O=swarm/X84/review/c2
for spec in "conic_split.py review 7 3:near_review" "conic_witness.py lane:witness_lane" "tie_balance.py review 3:tie_balance_review" "affine_uniform.py review:affine_uniform_review" "conic_split.py review 8 5:split85_review"; do
  cmd=${spec%%:*}; out=${spec##*:}
  s=$(date +%s)
  SW_TIMEOUT=3600 SW_MEM_GB=3 swarm/sw run X84 swarm/X84/$cmd > $O/rerun_$out.txt 2>&1
  echo "$cmd exit $? $(( $(date +%s) - s )) s" >> $O/rerun_times.txt
done
