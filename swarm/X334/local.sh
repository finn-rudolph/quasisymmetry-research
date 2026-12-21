#!/usr/bin/env bash
# From the repository root. Check the actual k_pole argument and the applications
# of the classification on a workstation. No .olean files for the probes.
# The large calculations and the use of their results are checked on the cluster.
set -euo pipefail
export SW_MEM_GB=4 LEAN_NUM_THREADS=1
base=lean-pressure
f=$base/QS/Proofs
mkdir -p "$base/scratch"
{
    echo module
    grep '^public import QS.Lib.ClockCurveExclusion\(Unit\|FrameEnd\|ShiftEnd\)$' "$f/ClockCurveExclusionLocal.lean"
    sed -n '/^public section/,/exact (v.pole_mode/p' "$f/ClockCurveExclusionLocal.lean"
    echo 'end EndPlace'
    echo 'end QS.ClockCurve.Curve'
    echo '#print axioms QS.ClockCurve.Curve.EndPlace.k_pole'
} >"$base/scratch/X334Pole.lean"
{
    echo module
    echo 'public import QS.Statements.PressureRows'
    for m in EarlyPairConic CubicPairConic CubicFirstConic; do
        sed -n '/import /p' "$f/$m.lean" | grep -vE 'QS.Proofs.(ActiveClockField|ParticularAlgebraicity|PressureRows|CubicPairConic|ThirdSpeedExclusion|ClockCurveExclusionLocalP5)$'
    done
    cat <<'LEAN'
open QS
section
variable (h24 : QS.ActiveClockField) (h19 : QS.PressureRows)
  (classification : ∀ u : QS.ClockCurve.Curve, Pressure.HasIncrementsOn u.d u.J →
    (u.Half5 ∧ u.Conic (1/2)) ∨ (u.Matched5 ∧ u.Conic 0) ∨ (u.Calm5 ∧ u.Conic (1/4)))
LEAN
    for m in EarlyPairConic CubicPairConic; do
        sed -n '/^namespace /,$p' "$f/$m.lean" | sed -E '
          s/ActiveClockField.proof/h24/g;s/PressureRows.proof/h19/g;s/u.conics5/classification u/g
          /^private theorem center |^public theorem /i include classification h24 h19 in
          s/center hj hr/center h24 h19 classification hj hr/
          s/PairConic.proof/PairConic.conditional/g'
    done
    echo end
    sed -n '/^namespace QS$/,/^public theorem CubicFirstConic.proof/{ /^public theorem CubicFirstConic.proof/!p; }' "$f/CubicFirstConic.lean"
    echo 'end QS'
    echo '#print axioms QS.CubicFirstConic.of_companions'
    echo '#print axioms QS.EarlyPairConic.conditional'
    echo '#print axioms QS.CubicPairConic.conditional'
} >"$base/scratch/X334Applications.lean"
# Isolate the level-four call sites that otherwise import the large checks.
# Reproduce the Setup definition exactly and stop before using the filters.
{
    echo module
    echo 'public import QS.Lib.ClockCurveExclusionCases'
    echo 'import QS.Statements.ClockCurveExclusion'
    echo 'import QS.Statements.PressureRows'
    echo 'noncomputable section'
    echo 'namespace QS.ClockCurve.Curve.Harmonic'
    grep '^def slope ' "$base/QS/Lib/ClockHarmonicJets.lean"
    sed -n '/^structure Setup /,/^$/p' "$base/QS/Lib/ClockHarmonicInput.lean"
    echo 'end QS.ClockCurve.Curve.Harmonic'
    sed -n '/^namespace QS.ClockCurve.Curve$/,/^variable /p' "$f/ClockCurveExclusionFilters.lean"
    for pair in Half:false Matched:true; do
        kind=${pair%:*}
        r=${pair#*:}
        sed -n "/^theorem $kind.filter /,/^    ⟨h6/p" "$f/ClockCurveExclusionFilters.lean" |
            sed -E "s/$kind.filter/$kind.setup_probe/; s/u.meanAt\^2 \+ .* = 0 := by/Harmonic.Setup u U $r := by/"
        echo '  exact hs'
        echo "#print axioms $kind.setup_probe"
    done
    echo 'end QS.ClockCurve.Curve'
    cat <<'LEAN'
open QS
theorem level_four (h24 : QS.ActiveClockField) (h19 : QS.PressureRows)
    (exclude : ∀ u : QS.ClockCurve.Curve, u.lvl = 4 →
      Pressure.HasIncrementsOn u.d u.J → False) : QS.ClockCurveExclusion := by
LEAN
    sed -n '/^  intro d J/,$p' "$f/ClockCurveExclusion.lean" |
        sed 's/QS.ActiveClockField.proof/h24/;s/QS.PressureRows.proof/h19/;s/u.exclude/exclude u/'
    echo '#print axioms level_four'
} >"$base/scratch/X334Six.lean"
for t in X334Pole X334Applications X334Six; do
    log=$base/scratch/$t.log
    swarm/sw lean-pressure X334 lake lean "scratch/$t.lean" >"$log" 2>&1 ||
        { tail -100 "$log"; exit 1; }
    grep 'depends on axioms:' "$log"
    if grep 'depends on axioms:.*sorryAx' "$log"; then exit 1; fi
done
