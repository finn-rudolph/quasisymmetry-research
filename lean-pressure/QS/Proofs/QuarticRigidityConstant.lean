module

public import QS.Proofs.QuarticRigidityCircle
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Tactic.LinearCombination

/-! Constant curvature at P5. On the real circle x² + T² = H,
three real coefficients suffice to exclude motion. -/

@[expose] public section

namespace QS.Quartic.FixedK

open Polynomial

variable {d : PressureData} {J : Set ℝ} {k H : ℝ}


/-- X85 bounded face on the line T = 0. Only the two specified
coefficients of the undivided rows are needed. -/
theorem zero_T_rows (h : FixedK d J k) (hT : ∀ l ∈ J, d.Yc l = 0) :
    ∃ p q : ℝ[X],
      (∀ l ∈ J, (k ^ 2 * d.profiles.n / 4) * Pressure.Q d 3 l = p.eval (d.x l) ∧
        (5 * d.profiles.n ^ 3 / 108) * Pressure.Q d 4 l = q.eval (d.x l)) ∧
      p.coeff 6 = 13 * k ^ 2 * d.profiles.I₂ - 37 * d.profiles.n ∧
      q.coeff 10 = -91 * k ^ 2 * d.profiles.I₂ - 61 * d.profiles.n := sorry

/-- X85 algebraicity, pole balances (including bounded T over infinity)
and regular-function step on a regular moving subarc. -/
theorem constant_norm (h : FixedK d J k) (hx : ∀ l ∈ J, deriv d.x l ≠ 0)
    (hT : ∀ l ∈ J, d.Yc l ≠ 0) :
    ∃ H : ℝ, ∀ l ∈ J, d.x l ^ 2 + d.Yc l ^ 2 = H := sorry

theorem exclude_zero_T (h : FixedK d J k) (hx : ∀ l ∈ J, deriv d.x l ≠ 0)
    (hT : ∀ l ∈ J, d.Yc l = 0) : False := by
  obtain ⟨p, q, hv, ha, hb⟩ := h.zero_T_rows hT
  have hp : p = 0 := by
    apply eq_of_infinite_eval_eq
    apply (h.infinite_x hx).mono
    rintro _ ⟨l, hl, rfl⟩
    change p.eval _ = eval _ 0
    rw [← (hv l hl).1, (h.rows.1.2 l hl).2.2, mul_zero, eval_zero]
  have hq : q = 0 := by
    apply eq_of_infinite_eval_eq
    apply (h.infinite_x hx).mono
    rintro _ ⟨l, hl, rfl⟩
    change q.eval _ = eval _ 0
    rw [← (hv l hl).2, (h.rows.2 l hl).2.2, mul_zero, eval_zero]
  rw [hp, coeff_zero] at ha
  rw [hq, coeff_zero] at hb
  apply h.regular.transverse
  linear_combination (7 * ha + hb) / 320

theorem rigidity (h : FixedK d J k) : d.ConstantOn J := by
  by_contra hm
  obtain ⟨U, hu, hx, ht | ht⟩ := h.subarc hm
  · exact hu.exclude_zero_T hx ht
  · obtain ⟨_, he⟩ := hu.constant_norm hx ht
    exact hu.exclude_norm hx he

end QS.Quartic.FixedK
