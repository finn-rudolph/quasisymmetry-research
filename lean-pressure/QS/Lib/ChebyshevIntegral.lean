module

public import Mathlib.MeasureTheory.Integral.Prod
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Chebyshev's integral (covariance) inequality, M286 `J2_leanready.md` §6.2 (D0).

For a finite measure and two oppositely ordered functions, `(f x - f y)(g x - g y) ≤ 0`,
the covariance is nonpositive: `μ(α) ∫ f g ≤ (∫ f)(∫ g)`. The proof integrates
`(f x - f y)(g x - g y)` over `μ × μ`. -/

public section

namespace QS

open MeasureTheory

variable {α : Type*} [MeasurableSpace α] {μ : Measure α} [IsFiniteMeasure μ]

/-- The doubled covariance as a double integral:
`∫∫ (f x - f y)(g x - g y) = 2 (μ(α) ∫ f g - (∫ f)(∫ g))`. -/
theorem integral_prod_covariance {f g : α → ℝ} (hf : Integrable f μ) (hg : Integrable g μ)
    (hfg : Integrable (fun x => f x * g x) μ) :
    ∫ z, (f z.1 - f z.2) * (g z.1 - g z.2) ∂(μ.prod μ) =
      2 * (μ.real Set.univ * ∫ x, f x * g x ∂μ - (∫ x, f x ∂μ) * ∫ x, g x ∂μ) := by
  have h1 : Integrable (fun z : α × α => f z.1 * g z.1) (μ.prod μ) := hfg.comp_fst μ
  have h2 : Integrable (fun z : α × α => f z.1 * g z.2) (μ.prod μ) := hf.mul_prod hg
  have h3 : Integrable (fun z : α × α => g z.1 * f z.2) (μ.prod μ) := hg.mul_prod hf
  have h4 : Integrable (fun z : α × α => f z.2 * g z.2) (μ.prod μ) := hfg.comp_snd μ
  have expand : (fun z : α × α => (f z.1 - f z.2) * (g z.1 - g z.2)) =
      fun z => f z.1 * g z.1 - f z.1 * g z.2 - g z.1 * f z.2 + f z.2 * g z.2 := by
    funext z; ring
  rw [expand, integral_add, integral_sub, integral_sub, integral_prod_mul f g,
    integral_prod_mul g f]
  rotate_left
  · exact h1
  · exact h2
  · exact h1.sub h2
  · exact h3
  · exact (h1.sub h2).sub h3
  · exact h4
  have e1 : ∫ z, f z.1 * g z.1 ∂(μ.prod μ) = μ.real Set.univ * ∫ x, f x * g x ∂μ := by
    have := integral_prod_mul (μ := μ) (ν := μ) (fun x => f x * g x) (fun _ => (1 : ℝ))
    simp only [mul_one, integral_const, smul_eq_mul] at this
    rw [this, mul_comm]
  have e4 : ∫ z, f z.2 * g z.2 ∂(μ.prod μ) = μ.real Set.univ * ∫ x, f x * g x ∂μ := by
    have := integral_prod_mul (μ := μ) (ν := μ) (fun _ => (1 : ℝ)) (fun x => f x * g x)
    simp only [one_mul, integral_const, smul_eq_mul, mul_one] at this
    exact this
  rw [e1, e4]
  ring

/-- **Chebyshev's integral inequality** (D0): oppositely ordered functions have nonpositive
covariance. -/
theorem integral_mul_le_of_opposite {f g : α → ℝ} (hf : Integrable f μ) (hg : Integrable g μ)
    (hfg : Integrable (fun x => f x * g x) μ) (hopp : ∀ x y, (f x - f y) * (g x - g y) ≤ 0) :
    μ.real Set.univ * ∫ x, f x * g x ∂μ ≤ (∫ x, f x ∂μ) * ∫ x, g x ∂μ := by
  have key : ∫ z, (f z.1 - f z.2) * (g z.1 - g z.2) ∂(μ.prod μ) ≤ 0 :=
    integral_nonpos fun z => hopp z.1 z.2
  rw [integral_prod_covariance hf hg hfg] at key
  linarith

/-- The strict form of D0: if the double integrand is nonzero on a set of positive product
measure, the covariance is negative. -/
theorem integral_mul_lt_of_opposite {f g : α → ℝ} (hf : Integrable f μ) (hg : Integrable g μ)
    (hfg : Integrable (fun x => f x * g x) μ) (hopp : ∀ x y, (f x - f y) * (g x - g y) ≤ 0)
    (hpos : 0 < (μ.prod μ) (Function.support fun z : α × α => (f z.1 - f z.2) * (g z.1 - g z.2))) :
    μ.real Set.univ * ∫ x, f x * g x ∂μ < (∫ x, f x ∂μ) * ∫ x, g x ∂μ := by
  have hint : Integrable (fun z : α × α => -((f z.1 - f z.2) * (g z.1 - g z.2))) (μ.prod μ) := by
    have h1 : Integrable (fun z : α × α => f z.1 * g z.1) (μ.prod μ) := hfg.comp_fst μ
    have h2 : Integrable (fun z : α × α => f z.1 * g z.2) (μ.prod μ) := hf.mul_prod hg
    have h3 : Integrable (fun z : α × α => g z.1 * f z.2) (μ.prod μ) := hg.mul_prod hf
    have h4 : Integrable (fun z : α × α => f z.2 * g z.2) (μ.prod μ) := hfg.comp_snd μ
    refine (((h1.sub h2).sub h3).add h4).neg.congr (ae_of_all _ fun z => ?_)
    simp only [Pi.neg_apply, Pi.add_apply, Pi.sub_apply]
    ring
  have key : 0 < ∫ z, -((f z.1 - f z.2) * (g z.1 - g z.2)) ∂(μ.prod μ) := by
    rw [integral_pos_iff_support_of_nonneg
      (f := fun z : α × α => -((f z.1 - f z.2) * (g z.1 - g z.2)))
      (fun z => neg_nonneg.mpr (hopp z.1 z.2)) hint]
    simpa [Function.support_neg] using hpos
  rw [integral_neg, integral_prod_covariance hf hg hfg] at key
  linarith

end QS
