module

public import QS.Defs.Space
public import Mathlib.Analysis.Calculus.ContDiff.Defs
public import Mathlib.Analysis.Calculus.FDeriv.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Tactic.IntervalCases

/-! Diagonal fourth jets of a function invariant along a vector field (lane M216, companion 09;
reusable spatial jet tools, X156 lines 174–178).

* `multilinear_four_quartic`: on a two-dimensional family of directions, the diagonal of a
  real 4-linear form is a binary quartic (no symmetry needed).
* `iteratedFDeriv_four_add_field`, `hasDerivAt_iteratedFDeriv_four_variational`: for `Ψ` with
  `dΨ(B) = 0` on an open set and jets of orders one to three vanishing at a point, the diagonal
  fourth jet there ignores the direction `B`, and along an integral curve of `B` it is constant
  on solutions of the variational equation. Both are open: they are the third and fourth
  derivatives of `dΨ(B) = 0` by the Leibniz rule, where only the terms with `D⁴Ψ` and `D⁵Ψ`
  survive, combined with the symmetry of `D⁴Ψ` and `D⁵Ψ`. Mathlib has neither the Leibniz
  formula for iterated derivatives of a bilinear pairing nor the symmetry of iterated
  derivatives of `C^∞` (as opposed to analytic) functions. -/

public section

namespace QS.ZeroMoment

open scoped ContDiff

/-- The diagonal of a real 4-linear form on the span of two vectors is a binary quartic. -/
theorem multilinear_four_quartic (M : ContinuousMultilinearMap ℝ (fun _ : Fin 4 => E3) ℝ)
    (e₁ e₂ : E3) :
    ∃ c₀ c₁ c₂ c₃ c₄ : ℝ, ∀ u v : ℝ,
      M (fun _ => u • e₁ + v • e₂) =
        c₄ * u ^ 4 + c₃ * u ^ 3 * v + c₂ * u ^ 2 * v ^ 2 + c₁ * u * v ^ 3 + c₀ * v ^ 4 := by
  classical
  set X : Finset (Fin 4) → ℝ := fun s => M (s.piecewise (fun _ => e₁) (fun _ => e₂)) with hX
  refine ⟨∑ s, if s.card = 0 then X s else 0, ∑ s, if s.card = 1 then X s else 0,
    ∑ s, if s.card = 2 then X s else 0, ∑ s, if s.card = 3 then X s else 0,
    ∑ s, if s.card = 4 then X s else 0, fun u v => ?_⟩
  have h1 : (fun _ : Fin 4 => u • e₁ + v • e₂) = (fun _ => u • e₁) + (fun _ => v • e₂) := rfl
  have h2 : ∀ s : Finset (Fin 4),
      M (s.piecewise (fun _ => u • e₁) (fun _ => v • e₂)) =
        u ^ s.card * v ^ (4 - s.card) * X s := by
    intro s
    have hs : s.piecewise (fun _ : Fin 4 => u • e₁) (fun _ => v • e₂) =
        fun i => (s.piecewise (fun _ => u) (fun _ => v) i) •
          s.piecewise (fun _ : Fin 4 => e₁) (fun _ => e₂) i := by
      funext i
      by_cases hi : i ∈ s <;> simp [Finset.piecewise, hi]
    rw [hs, M.map_smul_univ, Finset.prod_piecewise, smul_eq_mul]
    simp [Finset.prod_const, Finset.card_univ_sdiff, hX]
  rw [h1, M.map_add_univ]
  simp_rw [h2]
  simp only [Finset.sum_mul, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun s _ => ?_
  have hs : s.card ≤ 4 := by simpa using Finset.card_le_univ s
  rcases (show s.card = 0 ∨ s.card = 1 ∨ s.card = 2 ∨ s.card = 3 ∨ s.card = 4 by omega) with
    h | h | h | h | h <;> simp [h] <;> ring

/-- **Open.** The diagonal fourth jet ignores the field direction where the lower jets vanish:
`D⁴Ψ(B, ·, ·, ·) = 0` from the third derivative of `dΨ(B) = 0`, and the symmetry of `D⁴Ψ`. -/
theorem iteratedFDeriv_four_add_field {Ψ : E3 → ℝ} {B : E3 → E3} {W : Set E3} (hW : IsOpen W)
    (hΨ : ContDiffOn ℝ ∞ Ψ W) (hB : ContDiffOn ℝ ∞ B W)
    (hinv : ∀ y ∈ W, fderiv ℝ Ψ y (B y) = 0) {x : E3} (hx : x ∈ W)
    (hjet : ∀ j : ℕ, 1 ≤ j → j ≤ 3 → iteratedFDeriv ℝ j Ψ x = 0) (c : ℝ) (e : E3) :
    iteratedFDeriv ℝ 4 Ψ x (fun _ => c • B x + e) = iteratedFDeriv ℝ 4 Ψ x (fun _ => e) :=
  sorry

/-- **Open.** Along an integral curve of `B` through points where the lower jets vanish, the
diagonal fourth jet on a solution of the variational equation is stationary:
`D⁵Ψ(B, ξ⁴) + 4 D⁴Ψ(DB ξ, ξ³) = 0` from the fourth derivative of `dΨ(B) = 0`, and symmetry. -/
theorem hasDerivAt_iteratedFDeriv_four_variational {Ψ : E3 → ℝ} {B : E3 → E3} {W : Set E3}
    (hW : IsOpen W) (hΨ : ContDiffOn ℝ ∞ Ψ W) (hB : ContDiffOn ℝ ∞ B W)
    (hinv : ∀ y ∈ W, fderiv ℝ Ψ y (B y) = 0) {η ξ : ℝ → E3} {t : ℝ} (ht : η t ∈ W)
    (hjet : ∀ j : ℕ, 1 ≤ j → j ≤ 3 → iteratedFDeriv ℝ j Ψ (η t) = 0)
    (hη : HasDerivAt η (B (η t)) t) (hξ : HasDerivAt ξ (fderiv ℝ B (η t) (ξ t)) t) :
    HasDerivAt (fun t => iteratedFDeriv ℝ 4 Ψ (η t) (fun _ => ξ t)) 0 t :=
  sorry

end QS.ZeroMoment
