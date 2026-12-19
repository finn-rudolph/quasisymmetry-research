#!/usr/bin/env bash
# Pilot the exact 20 by 20 minor and resultant checks after sharing rows.
set -euo pipefail
mkdir -p lean-pressure/scratch
{
  sed '/^-- Each minor/,/^    by decide +kernel/d; /^end QS.ClockProfile.Witness/d' \
    lean-pressure/QS/Data/ClockSylvesterTests.lean
  cat <<'LEAN'
set_option maxRecDepth 32768
-- Check all 26 values of W in one row of the first grid.
set_option maxHeartbeats 1000000000 in
example : Modular.allThrough 25 (fast.minorPoint fast.cachedRow .f fastData.f 1) = true := by
  decide +kernel
-- Evaluate the remaining two fast matrices at one interior point.
set_option maxHeartbeats 100000000 in
example : fast.minorPoint fast.cachedRow .h fastData.h 1 1 = true ∧
    fast.minorPoint fast.cachedRow .k fastData.k 1 1 = true := by decide +kernel
-- Include all three linear matrices, with their larger denominators.
set_option maxHeartbeats 100000000 in
example : linear.minorPoint linear.cachedRow .f linearData.f 1 1 = true ∧
    linear.minorPoint linear.cachedRow .h linearData.h 1 1 = true ∧
    linear.minorPoint linear.cachedRow .k linearData.k 1 1 = true := by decide +kernel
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
