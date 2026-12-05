#!/usr/bin/env bash
# Own-engine check of the three angular coefficients at 8 rate pairs x 3 values of X0 (hence of o). From the repo root.
cd "$(dirname "$0")/../../../.." || exit 1
for rh in "2 3" "5/3 -7/2" "-4/5 9/7" "7 -2/9" "11/4 13/6" "-5/2 -3/7" "1/6 8/3" "3/7 -11/5"; do
  for X0 in 1 2 1/3; do
    s=$(date +%s)
    SW_MEM_GB=2 swarm/sw run X84 swarm/X84/review/c5/V6_own.py $rh $X0 4 2>&1 | grep "^r0\|lambda\|agree\|DISAG\|Error\|assert"
    echo "  ($(( $(date +%s) - s )) s)"
  done
done
