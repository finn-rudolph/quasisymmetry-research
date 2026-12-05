#!/usr/bin/env bash
cd "$(dirname "$0")/../../.."
o=swarm/X84/review
: > $o/TIMES.txt
for cmd in "own_spin.py" "own_spin_l2.py" "own_infinity.py" "compare_lane_rows.py" "compare_limits.py" "own_transverse.py moving 1 12" "own_transverse.py moving 3 12" "own_transverse.py constant 1 12" "own_transverse.py constant 2 12" "own_transverse.py moving 1 14" "own_maximal.py" "own_faces.py"; do
  t0=$(date +%s.%N)
  env SW_CORES=0-7 SW_MEM_GB=2 SW_TIMEOUT=1800 swarm/sw run X84 $o/$cmd > /dev/null 2>&1
  st=$?
  echo "$cmd status=$st time=$(echo "$(date +%s.%N) - $t0" | bc | cut -c1-6)s" >> $o/TIMES.txt
done
echo done >> $o/TIMES.txt
