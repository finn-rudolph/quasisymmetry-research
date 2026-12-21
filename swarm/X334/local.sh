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
for t in X334Pole X334Applications; do
    log=$base/scratch/$t.log
    swarm/sw lean-pressure X334 lake lean "scratch/$t.lean" >"$log" 2>&1 ||
        { tail -100 "$log"; exit 1; }
    grep 'depends on axioms:' "$log"
    if grep 'depends on axioms:.*sorryAx' "$log"; then exit 1; fi
done
