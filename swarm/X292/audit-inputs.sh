#!/usr/bin/env bash
# Reproduce the two scratch audit inputs from the worktree root.
# The conditional file checks only the implication from the pending test.
set -eu
cd lean-pressure
mkdir -p scratch
{
  cat <<'LEAN'
module
public import QS.Proofs.AlgIsotropicLimit
public import QS.Proofs.AlgIsotropicPlace
public import QS.Proofs.TransverseIsotropicLimit
LEAN
  sed '1d; /^variable {K/,$d; /^public import QS.Proofs.AlgIsotropicCheck/cpublic import QS.Proofs.AlgStarField\npublic import QS.Lib.AlgStarJet' QS/Proofs/AlgIsotropicRead.lean
  sed -n '/^def γ/,/^set_option maxRecDepth/{ /^set_option maxRecDepth/!p; }' QS/Proofs/AlgIsotropicCheck.lean
  sed -n '/^variable {K/,$p' QS/Proofs/AlgIsotropicRead.lean
  cat <<'LEAN'

namespace QS.ParticularAlg.Fast.Branch

variable {d : PressureData} {J : Set ℝ} {s : ℝ} {h : Chart d J s}
  {v : Place (polar h).k (polar h).G}

theorem Isotropic.tilt_of_test (cert : QS.Isotropic.Check.test = true) {u : Signed (polar h)}
    (f : FiniteFace (polar h) v) (g : Isotropic v u) (hx : ¬ v.Small (polar h).x) : False :=
  hx (g.limit f (QS.Isotropic.Check.rigid cert))

end QS.ParticularAlg.Fast.Branch

namespace QS.RankTransverse.V
open QS.MomentField QS.RankMixed.MixedArc
variable [CharZero LField] {z : Jet LField} {J : LField} {v : QS.MixedArc.Place LField}

theorem Path.iso_of_test (cert : QS.Isotropic.Check.test = true)
    (h : Path z) (hj : J^2 = -1)
    (q : Fast.Generic z J v)
    (p : Fast.Dominant z v) {j : LField} (e : j = J ∨ j = -J)
    (a : (Fast.chart z z.p).iso v j) : v.Small (z.X/z.p) 0 :=
  Fast.Angle.limit h hj q p e a (QS.Isotropic.Check.rigid cert)

end QS.RankTransverse.V
#print axioms QS.Isotropic.Check.rigid
#print axioms QS.ParticularAlg.Fast.Branch.Isotropic.tilt_of_test
#print axioms QS.RankTransverse.V.Path.iso_of_test

#print axioms QS.ParticularAlg.Fast.Branch.Fixed.multiplicative_arc
#print axioms QS.Isotropic.approach
#print axioms QS.Isotropic.System.exclusion
#print axioms QS.Isotropic.finite_iso
#print axioms QS.ParticularAlg.Fast.Branch.Signed.tilted_prime
#print axioms QS.RankTransverse.V.Fast.Angle.Signed.tilted_prime
#print axioms QS.ParticularAlg.Fast.Branch.Isotropic.limit
#print axioms QS.RankTransverse.V.Fast.Angle.limit
LEAN
} > scratch/X292conditional.lean

cat > scratch/X292axioms.lean <<'LEAN'
module
import QS.Proofs.AlgIsotropicPlace
import QS.Proofs.AlgIsotropicRead
import QS.Proofs.AlgFastBranchPoleTests
import QS.Proofs.TransverseInvPath
import QS.Proofs.AlgIsotropicLimit
import QS.Proofs.TransverseIsotropicLimit

#print axioms QS.ParticularAlg.Fast.Branch.Fixed.multiplicative_arc
#print axioms QS.Isotropic.approach
#print axioms QS.Isotropic.System.exclusion
#print axioms QS.Isotropic.finite_iso
#print axioms QS.ParticularAlg.Fast.Branch.Signed.tilted_prime
#print axioms QS.RankTransverse.V.Fast.Angle.Signed.tilted_prime
#print axioms QS.ParticularAlg.Fast.Branch.Isotropic.limit
#print axioms QS.RankTransverse.V.Fast.Angle.limit
#print axioms QS.Isotropic.Check.direct
#print axioms QS.Isotropic.Check.rigid
#print axioms QS.ParticularAlg.Fast.Branch.Isotropic.tilt
#print axioms QS.RankTransverse.V.Path.iso_limit
LEAN
