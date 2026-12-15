module

public import QS.Proofs.TransverseAlgFrame
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Companion 13. Fast exclusions on the graded branch at (F). -/

@[expose] public section

namespace QS.RankTransverse.V.Fast

open QS.RankOne QS.ParticularAlg.Fast HahnSeries LaurentSeries

noncomputable section

variable {F : Type} [Field F]

variable [Algebra ℂ F] [Algebra ℝ F] [IsScalarTower ℝ ℂ F] [CharZero F⸨X⸩]
  {w : Frame F} {c : Profile}

/-- Extract just the two initial tilt constraints from the graded equations. -/
theorem first (h : Rows w c) : First w c := sorry

/-- Elimination through the L₆ comparison of X157/fast. -/
theorem second (h : Rows w c) (hv : w.v.coeff 1 = 0) (hx : w.x.coeff 1 = 0) :
    Second w c := sorry

/-- The four polynomial consequences of J₇, M₅, M₆ and the reductions
of N₈ and M₉ on the two remaining profile values. -/
theorem pair (h : Rows w c) (hv : w.v.coeff 1 = 0) (hx : w.x.coeff 1 = 0)
    (hf : c.higher 4 0 = 0) (he : defect c = 0)
    (hd : profile c = 0 ∨ profile c = -7/8) :
    Pair (w.u.coeff 1) (w.v.coeff 2) (w.u.coeff 3) (w.u.coeff 4) := sorry

/-- The seven affine coordinates at (F) in X157/fast. A point of the
closure is an evaluation of a subalgebra containing the coordinates. -/
def Center (z : Jet LField) (J : LField) : Prop :=
  let β := (z.p*z.D z.T - z.T*z.D z.p)/z.G
  z.p ≠ 0 ∧ ∃ (A : Subalgebra ℝ LField) (φ : A →ₐ[ℝ] LField),
    let atPt := fun x y : LField => ∃ h : x ∈ A, φ ⟨x,h⟩ = y
    atPt J J ∧ atPt (z.X/z.p) 0 ∧ atPt (z.T/z.p) 0 ∧
    atPt (z.D z.G/(2*z.G*z.p)) 1 ∧ atPt (β/z.p) 0 ∧ atPt (z.D β/z.p^2) 0 ∧
    atPt z.p⁻¹ 0 ∧ atPt (z.K/z.G) (-4)

def Visit (c : Profile) : Prop :=
  ∃ (F : Type) (_ : Field F) (_ : Algebra ℂ F) (_ : Algebra ℝ F) (_ : IsScalarTower ℝ ℂ F)
    (_ : CharZero F⸨X⸩) (w : Frame F) (O : Subalgebra ℂ F⸨X⸩),
    Rows w c ∧ Angular O (w.u.coeff 1) (w.v.coeff 2) (w.u.coeff 3)

theorem exclude (h : Rows w c) {O : Subalgebra ℂ F⸨X⸩}
    (a : Angular O (w.u.coeff 1) (w.v.coeff 2) (w.u.coeff 3)) : False := by
  have h1 := first h
  have h2 := second h h1.v h1.zero
  obtain ⟨e,d⟩ := h2.restrict
  exact (pair h h1.v h1.zero h2.flat e d).excludes a

end

end QS.RankTransverse.V.Fast
