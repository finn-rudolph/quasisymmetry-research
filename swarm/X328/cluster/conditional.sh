#!/usr/bin/env bash
# Workstation rehearsal, as in X330's 8021db7. Keep checks2, every
# coefficient and every pivot identity. Show checks3 and checks4 as
# explicit hypotheses in the final signature. Only run in scratch.
set -euo pipefail

src=lean-pressure/QS
jets=$src/Data/ThirdSpeedLowerJets.lean
pivots=$src/Data/ThirdSpeedPivots.lean
proof=$src/Proofs/ThirdSpeedExclusion.lean
out=lean-pressure/scratch
mkdir -p "$out"
{
    sed '/^import QS.Data.ThirdSpeedPivots$/d; /^\/-!/,$d' "$proof"
    sed -n '/^public import /{ /ThirdSpeedLowerJets/d; p; }' "$pivots"
    sed -n '/^@\[expose\]/,/^  decide +kernel/p' "$jets"
    sed -n '/^\/-- .* times Q3/,/^end$/{ /^-- Share/,/^  decide +kernel/d; /^end$/d; p; }' "$jets"
    sed -n '/^def solveB11 :/,$p' "$pivots"
    echo end
    echo '#print axioms QS.ThirdSpeed.checks2'

    echo 'open QS.Conic QS.PressureInput QS.ThirdSpeed'
    sed -n '/^theorem checks[34]/,/^  decide +kernel/{
      /^  decide +kernel/d
      s/^theorem checks/variable (checks/
      s/ = true := by$/ = true)/
      p
    }' "$jets"
    sed -n '/^namespace QS.ThirdSpeed/,$ {
      /^private theorem rows /i include checks3 checks4 in
      /The arithmetic obstruction also/i include checks3 checks4 in
      /^public theorem ThirdSpeedExclusion.proof/i include checks3 checks4 in
      s/:= rows h hp/:= rows checks3 checks4 h hp/
      s/exact ThirdSpeed.excluded (/exact ThirdSpeed.excluded checks3 checks4 (/
      s/ThirdSpeedExclusion.proof/ThirdSpeedExclusion.of_columns/
      p
    }' "$proof"
    echo '#check QS.ThirdSpeedExclusion.of_columns'
    echo '#print axioms QS.ThirdSpeedExclusion.of_columns'
} >"$out/X328conditional.lean"
/usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' \
    swarm/sw lean-pressure X328 lake lean scratch/X328conditional.lean 2>&1 | tee "$out/X328conditional.log"
grep -Fq "'QS.ThirdSpeedExclusion.of_columns' depends on axioms: [propext, Classical.choice, Quot.sound]" \
    "$out/X328conditional.log"
