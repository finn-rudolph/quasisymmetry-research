module

public import QS.Proofs.QuarticRigidityFixedK
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

/-! Constant curvature at P5. On the real circle x² + T² = H,
three real coefficients suffice to exclude motion. -/

@[expose] public section

namespace QS.Quartic.FixedK

open Polynomial

variable {d : PressureData} {J : Set ℝ} {k H : ℝ}

noncomputable def B (d : PressureData) : ℝ :=
  4 * d.profiles.b 2 0 - 2 * d.profiles.b 0 2 + d.profiles.pp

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

/-- X85 final conic computation in real coordinates. Put T = Yc,
Dx = x² + n²(1-k⁻⁴) + 2nT/k², DT = -x Dx/T. Reduce by x² = H - T². -/
theorem norm_Q2 (h : FixedK d J k) (hT : ∀ l ∈ J, d.Yc l ≠ 0)
    (he : ∀ l ∈ J, d.x l ^ 2 + d.Yc l ^ 2 = H) :
    ∃ p q : ℝ[X],
      (∀ l ∈ J, d.Yc l * Pressure.Q d 2 l = p.eval (d.Yc l) + d.x l * q.eval (d.Yc l)) ∧
      3 * p.coeff 3 = B d * k ^ 2 + 4 * H - 4 * d.profiles.I₂ ^ 2 + 2 * k ^ 2 ∧
      3 * k ^ 2 * p.coeff 2 =
        4 * d.profiles.n * (B d * k ^ 2 - 4 * H + d.profiles.I₂ ^ 2 - 2 * k ^ 2) := sorry

/-- Same reduction for C₃₂, clearing eight powers of T. -/
theorem norm_C32 (h : FixedK d J k) (hT : ∀ l ∈ J, d.Yc l ≠ 0)
    (he : ∀ l ∈ J, d.x l ^ 2 + d.Yc l ^ 2 = H) :
    ∃ p q : ℝ[X],
      (∀ l ∈ J, d.Yc l ^ 8 * Pressure.C d 3 2 l = p.eval (d.Yc l) + d.x l * q.eval (d.Yc l)) ∧
      12 * p.coeff 11 =
        25 * B d * k ^ 2 + 260 * H - 20 * d.profiles.I₂ ^ 2 + 19 * k ^ 2 := sorry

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

theorem exclude_norm (h : FixedK d J k) (hx : ∀ l ∈ J, deriv d.x l ≠ 0)
    (hT : ∀ l ∈ J, d.Yc l ≠ 0) (he : ∀ l ∈ J, d.x l ^ 2 + d.Yc l ^ 2 = H) :
    False := by
  obtain ⟨p, q, hv, ha, hb⟩ := h.norm_Q2 hT he
  obtain ⟨r, s, hw, hc⟩ := h.norm_C32 hT he
  have hp : p = 0 := h.even_zero hx he (q := q) (by
    intro l hl
    rw [← hv l hl, (h.rows.1.2 l hl).1, mul_zero])
  have hr : r = 0 := h.even_zero hx he (q := s) (by
    intro l hl
    rw [← hw l hl, (h.rows.1.2 l hl).2.1, mul_zero])
  rw [hp, coeff_zero, mul_zero] at ha hb
  rw [hr, coeff_zero, mul_zero] at hc
  have hb' := (mul_eq_zero.mp hb.symm).resolve_left
    (mul_ne_zero (by norm_num) h.regular.transverse)
  have hu : 288 * H + 33 * k ^ 2 = 0 := by
    linear_combination 9 * ha - 16 * hb' - hc
  obtain ⟨t, ht⟩ := h.nonempty
  have hH : 0 ≤ H := (he t ht) ▸ add_nonneg (sq_nonneg _) (sq_nonneg _)
  nlinarith [sq_pos_of_pos h.pos]

theorem rigidity (h : FixedK d J k) : d.ConstantOn J := by
  by_contra hm
  obtain ⟨U, hu, hx, ht | ht⟩ := h.subarc hm
  · exact hu.exclude_zero_T hx ht
  · obtain ⟨_, he⟩ := hu.constant_norm hx ht
    exact hu.exclude_norm hx ht he

end QS.Quartic.FixedK
