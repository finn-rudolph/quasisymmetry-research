#!/usr/bin/env bash
# Two kernel checks of the column ordering, with all candidate coefficients.
set -euo pipefail
mkdir -p lean-pressure/scratch
{
  sed '/^-- Each minor/,/^    by decide +kernel/d; /^end QS.ClockProfile.Witness/d' \
    lean-pressure/QS/Data/ClockSylvesterTests.lean
  cat <<'LEAN'
-- Check the equal-height determinant on the fast profile.
set_option maxHeartbeats 10000000 in
example : fast.resultPoint 25 25 fastData.f fastData.h fastData.P 1 = true := by decide +kernel
-- Check the unequal-height determinant on the linear profile.
set_option maxHeartbeats 10000000 in
example : linear.resultPoint 25 24 linearData.f linearData.k linearData.Q 1 = true := by decide +kernel
end QS.ClockProfile.Witness
LEAN
} > lean-pressure/scratch/X274sample.lean
SW_MEM_GB=5 swarm/sw lean-pressure X274 lake lean scratch/X274sample.lean
