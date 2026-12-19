#!/usr/bin/env bash
# From the worktree root, make the local checks and the cluster axiom query.
set -euo pipefail
src=lean-pressure/QS/Proofs/AlgIsotropicCheck.lean
dir=lean-pressure/scratch
mkdir -p "$dir"

small_test() {
  sed '/^  all fields 19 &&$/,/^  compare 18 /c\  all fields 5 \&\& compare 4 1 fourth'
  echo '#print axioms QS.Isotropic.Check.direct'
}
git show "0607579:$src" | small_test > "$dir/X309Base.lean"
small_test < "$src" > "$dir/X309Small.lean"

# Specify the transformed test directly, then prove equality by the exact
# unfolding and rewriting steps from the production proof. No evaluation.
{
  sed '/^set_option maxRecDepth/,$d' "$src"
  echo 'namespace Indexed'
  sed -n '/^def solve /,/^def state /p
          /^def fields /,/^  add (SeriesJet.euler R)/p
          /^def compare /,/^  compare 18 /p' "$src" |
    sed 's/^def /private def /; s/SeriesJet.subst/applyForm/g; s/(neg (mul /(neg (conv /'
  echo 'end Indexed'
  echo 'private theorem reindex : test = Indexed.test := by'
  sed -n '/^  unfold test /,/^  simp only /p' "$src"
  cat <<'LEAN'
  unfold Indexed.test Indexed.fields Indexed.compare Indexed.residual
    Indexed.state Indexed.expand Indexed.extend Indexed.solve
  rfl

#print axioms reindex
end
end QS.Isotropic.Check
LEAN
} > "$dir/X309Logic.lean"

cat > "$dir/X309Axioms.lean" <<'LEAN'
module
import QS.Proofs.AlgIsotropicCheck
#print axioms QS.Isotropic.Check.direct
LEAN

# Test the supplied application in 20 without building other directions
# in AlgFastBranchPoleTests. Copy the section and theorem verbatim.
pole=lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean
{
  cat <<'LEAN'
module
public import QS.Proofs.AlgIsotropicLimit
import QS.Proofs.AlgIsotropicRead
import QS.Proofs.TransverseIsotropicLimit
import QS.Proofs.TransverseInvPath

LEAN
  sed -n '/^@\[expose\] public section$/,/^  {v : Place /p
          /^theorem Isotropic.tilt /,/^  hx (g.limit /p' "$pole"
  cat <<'LEAN'

end
end QS.ParticularAlg.Fast.Branch

theorem isotropicRigid : QS.Isotropic.Rigid :=
  QS.Isotropic.Check.rigid QS.Isotropic.Check.direct

#print axioms QS.Isotropic.Check.direct
#print axioms QS.Isotropic.Check.rigid
#print axioms isotropicRigid
#print axioms QS.ParticularAlg.Fast.Branch.Isotropic.limit
#print axioms QS.ParticularAlg.Fast.Branch.Isotropic.tilt
#print axioms QS.RankTransverse.V.Fast.Angle.limit
#print axioms QS.RankTransverse.V.Path.iso_limit
LEAN
} > "$dir/X309Applications.lean"
