#!/usr/bin/env bash
# Quick workstation check of the argument at 572441c while jets is in
# the queue. The Q₂ check stays. The whole degree-3 and degree-4
# checks become theorem arguments, without introducing any new axioms.
# Only the real cluster build checks those last two hypotheses.
set -euo pipefail

src=lean-pressure/QS
jets=$src/Data/FullSpeedLowerJets.lean
pivots=$src/Data/FullSpeedPivots.lean
proof=$src/Proofs/FullSpeedTest.lean
out=lean-pressure/scratch
mkdir -p "$out"
{
    echo module
    sed -n '/^public import /{ /Data.FullSpeedLowerJets/!p; }' "$pivots"
    sed -n '/import /{ /Data.FullSpeedPivots/!p; }' "$proof"
    # Retain all the data and the first check, then all pivot proofs.
    awk '/^public import / {body=1; next}
         /^-- Share/ {skip=(++degree>1)}
         body && !skip {print}
         /^  decide [+]kernel/ {skip=0}' "$jets"
    sed '1,/^public import .*TestPole/d' "$pivots"

    # Use the exact types from the two remaining check declarations.
    echo 'open QS.FullSpeed QS.PressureInput QS.Conic'
    echo section
    sed -n '/^theorem checks[34]/,/= true := by/{
        s/^theorem /variable (/
        s/= true := by/= true)/
        p
    }' "$jets"
    sed '1,/^import Mathlib.Tactic.LinearCombination/d
         /The arithmetic obstruction at/i include checks3 checks4
         /^namespace QS$/i include checks3 checks4
         s/FullSpeed.nonzero (l₀/FullSpeed.nonzero checks3 checks4 (l₀/
         s/FullSpeedTest_of ConicFifthSlots.proof/FullSpeedTest_of checks3 checks4 ConicFifthSlots.proof/' "$proof"
    echo end
    echo '#check QS.FullSpeedTest_of'
    echo '#print axioms QS.FullSpeedTest_of'
    echo '#print axioms QS.FullSpeedTest.proof'
} >"$out/X329Rehearsal.lean"

swarm/sw lean-pressure X329 lake lean scratch/X329Rehearsal.lean | tee "$out/X329Rehearsal.log"
grep -Fq "'QS.FullSpeedTest_of' depends on axioms: [propext, Classical.choice, Quot.sound]" "$out/X329Rehearsal.log"
