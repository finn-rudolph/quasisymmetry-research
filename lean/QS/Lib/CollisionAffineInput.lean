module

public import QS.Lib.CollisionJetEvaluation
import Mathlib.Tactic.FinCases

public section
namespace QS.TStar.Grading
open MvPolynomial

/-- The seven scalar input coefficients, prior to any pivot solve. The first
six differentiate the boundary quadratic algebra and the seventh differentiates
the frozen row in h. The source is M162 q.md §6 and REVIEW A1–A3. -/
theorem frozen_collision_affine_entry {R : Type} [CommRing R] [Algebra ℚ R] (c : ℂ →+* R)
    (k : Constants ℂ) (hk : k.dl = 1) (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0)
    (z : R) (i : Fin 24) (im : Bool) (j : Fin 7) :
    eval (pivotBase c (splitRoot c k q z)) (pderiv j (rowComponent c k q z i im)) =
      (JetExpr.affineEntry i im j).value (jetLetters c k q z) := sorry

theorem frozen_affine_at {R : Type} [CommRing R] [Algebra ℚ R] (c : ℂ →+* R)
    (k : Constants ℂ) (hk : k.dl = 1) (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0) (z : R) :
    AffineAt c k q z := by
  intro p i im
  rw [layerPart_eq,Fin.sum_univ_castSucc]
  simp only [frozen_collision_affine_entry c k hk q hq]
  change _ + _ * 1 = _ + _
  rw [mul_one,add_comm]
  congr 1

end QS.TStar.Grading
