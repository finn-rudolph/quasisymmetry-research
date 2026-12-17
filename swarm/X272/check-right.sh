#!/usr/bin/env bash
# Generate the small locked test and the axiom query for the full cluster target.
set -euo pipefail
src=lean-pressure/QS/Proofs/TransverseCenterRightDirect.lean
solver=lean-pressure/QS/Proofs/TransverseCenterSolver.lean
dir=lean-pressure/scratch
mkdir -p "$dir"
{
  sed '/^-- Check the six velocity/,$d' "$src"
  echo 'open QS.Cert QS.ParticularAlg.Fast.Branch.Signed.StarSeries'
  echo 'namespace Indexed'
  sed -n '/^def solve /,/^def rate /p
          /^def fields /,/^    (scale 32 /p
          /^def last /,/^def check /p' "$solver" |
    sed 's/^def /private def /; s/SeriesJet.subst/applyForm/g; /^private def coord /d'
  echo 'end Indexed'
  echo 'private theorem reindex : check = Indexed.check := by'
  sed -n '/^  unfold check /,/^  simp only /p' "$src"
  cat <<'LEAN'
  unfold Indexed.check Indexed.fields Indexed.anchors Indexed.outputs Indexed.last
    Indexed.modelM Indexed.modelN Indexed.rate Indexed.state Indexed.expand Indexed.extend Indexed.solve
  rfl

private theorem small : (all fields 5 && anchors) = true := by
  unfold fields anchors modelM state expand extend solve
  simp only [← applyForm_eq]
  decide +kernel

#print axioms reindex
#print axioms small
end
end QS.RankTransverse.V.Fast.Angle.Right.Compute
LEAN
} >"$dir/X272Indexed.lean"

cat >"$dir/X272Direct.lean" <<'LEAN'
module
import QS.Proofs.TransverseCenterRightDirect
#print axioms QS.RankTransverse.V.Fast.Angle.Right.Compute.direct
LEAN
