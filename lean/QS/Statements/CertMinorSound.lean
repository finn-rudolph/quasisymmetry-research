module

public import QS.Defs.CertMinor
public import Mathlib.LinearAlgebra.Matrix.Rank
public import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
public import Mathlib.Algebra.Field.Rat

@[expose] public section

namespace QS

open Cert

/-- `lean/statements/CertElimDet.md`, statement 3 (inventory kind 8, a nonzero minor mod one prime; M173's salted
packed rows with segments, `swarm/M173/result.md` §3, `swarm/M173/REVIEW.md` verdicts 4, 7). If a stored minor
passes the head check and every segment, then its determinant over `ℤ` is nonzero, and the rank over `ℚ` of the
stored matrix is at least the order of the minor. -/
def CertMinorSound : Prop :=
  ∀ c : MinorCert, minorHead c = true → (∀ k, k ≤ c.cps.length → minorSeg c k = true) →
    (minorMat c).det ≠ 0 ∧ c.rowSel.length ≤ ((fullMat c).map (Int.cast : ℤ → ℚ)).rank

end QS
