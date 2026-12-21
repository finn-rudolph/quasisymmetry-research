#!/usr/bin/env bash
# Typecheck the actual, closed inputs of the final proof locally.
# Exactly 2 recurrence and 24 displacement decisions become hypotheses.
set -euo pipefail
dst=lean-pressure/scratch/X333Rehearsal.lean
mkdir -p lean-pressure/scratch
{
    echo module
    echo "import QS.Proofs.FifthApply"
    for s in Full Half; do
        sed -n '/^namespace QS.Conic\./,/^def displacement/p' "lean-pressure/QS/Data/FifthShape$s.lean"
        echo end
        echo "end QS.Conic.${s}Shape"
    done
    echo "open QS.Fifth.Arithmetic QS.Conic QS.PressureInput QS.Fifth.Recode"
    echo "namespace QS"
    echo "theorem rehearse"
    for s in Full Half; do
        echo "    (h$s : eqvT (Conic.four .${s,,}) ${s}Shape.displacement = true)"
        i=1
        if test "$s" = Half; then i=2; fi
        sed -n "/^theorem lower_V/{ s/^theorem lower_/    (h${s}_/;p; }
          /^    partCheck /{s/ input_/ Speed$i.input_/; s/ := by$/)/;p;}" "lean-pressure/QS/Data/FifthBridge$s.lean"
    done
    echo '    : ConicFifthSlots := by'
    for s in Full Half; do
        i=1
        if test "$s" = Half; then i=2; fi
        echo "  have g$s : Speed$i.ShapeOK ${s}Shape.displacement :="
        echo "    {"
        sed -n "s/^  \(V.*\) := lower_/      \1 := h${s}_/p" "lean-pressure/QS/Data/FifthBridge$s.lean"
        echo "    }"
    done
    echo '  exact Fifth.from_shapes hFull hHalf gFull gHalf'
    echo 'end QS'
    echo '#print axioms QS.rehearse'
} > "$dst"
/usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' swarm/sw lean-pressure X333 lake lean scratch/X333Rehearsal.lean
