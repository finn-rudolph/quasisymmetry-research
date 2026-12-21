#!/usr/bin/env bash
# Local preflight for 23H when the full jet check requires the cluster.
# Keep checks2 and every pivot identity. Pass exactly checks3 and checks4
# as hypotheses to the application, including them in the printed signature.
set -euo pipefail
out=lean-pressure/scratch
mkdir -p "$out"
jets=lean-pressure/QS/Data/HalfSpeedLowerJets.lean
pivots=lean-pressure/QS/Data/HalfSpeedPivots.lean
proof=lean-pressure/QS/Proofs/HalfSpeedTest.lean
{
    sed '/^import QS.Data.HalfSpeedPivots$/d; /^\/-!/,$d' "$proof"
    sed -n '/^public import /{ /HalfSpeedLowerJets/d; p; }' "$pivots"

    # Concatenate the data in a single scratch module. Preserve the actual Q₂ check.
    sed -n '/^@\[expose\]/,/^  decide +kernel/p' "$jets"
    sed -n '/^\/-- .* times Q3/,/^end$/{ /^-- Share/,/^  decide +kernel/d; /^end$/d; p; }' "$jets"
    sed -n '/^def solveB11 :/,$p' "$pivots"
    echo end
    echo '#print axioms QS.HalfSpeed.checks2'

    echo 'open QS.Conic QS.PressureInput QS.HalfSpeed'
    sed -n '/^theorem checks[34]/,/^  decide +kernel/{
      /^  decide +kernel/d
      s/^theorem checks/variable (checks/
      s/ = true := by$/ = true)/
      p
    }' "$jets"
    sed -n '/^namespace QS.HalfSpeed/,$ {
      /At the common point of the four/i include checks3 checks4 in
      /The half-speed exclusion with the fifth-row/i include checks3 checks4 in
      /^public theorem HalfSpeedTest.proof/i include checks3 checks4 in
      s/exact HalfSpeed.nonzero (/exact HalfSpeed.nonzero checks3 checks4 (/
      s/:= HalfSpeedTest_of ConicFifthSlots.proof/:= HalfSpeedTest_of checks3 checks4 ConicFifthSlots.proof/
      p
    }' "$proof"
    echo '#check QS.HalfSpeedTest_of'
    echo '#print axioms QS.HalfSpeedTest_of'
    echo '#print axioms QS.ConicFifthSlots.proof'
    echo '#print axioms QS.HalfSpeedTest.proof'
} >"$out/X330conditional.lean"
/usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' \
    swarm/sw lean-pressure X330 lake lean scratch/X330conditional.lean 2>&1 | tee "$out/X330conditional.log"
grep -Fq "'QS.HalfSpeedTest_of' depends on axioms: [propext, Classical.choice, Quot.sound]" \
    "$out/X330conditional.log"
