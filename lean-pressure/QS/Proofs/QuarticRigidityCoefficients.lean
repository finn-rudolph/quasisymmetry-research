module

public import QS.Proofs.QuarticRigidityPhases
public import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Topology.Separation.Connected
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Coefficient extraction for the two real conics. After squaring and
extending a polynomial identity, *negative* real arguments separate the
two sheets. No assertions about the range of K off the given arc are needed. -/

@[expose] public section

namespace QS.Quartic

open Polynomial

noncomputable section

variable {J : Set ℝ} {d : PressureData} {A ω : ℝ}

theorem infinite_sq (h : d.RegularOn J) (hj : IsPreconnected J) (hm : d.MovesOn J) :
    (d.kSq '' J).Infinite := by
  have hc : ContinuousOn d.kSq J := h.curvature.continuousOn.pow 2
  apply (hj.image d.kSq hc).infinite_of_nontrivial
  obtain ⟨x, hx, y, hy, he⟩ := hm
  refine ⟨_, Set.mem_image_of_mem _ hx, _, Set.mem_image_of_mem _ hy, ?_⟩
  change d.k x ^ 2 ≠ d.k y ^ 2
  intro hv
  exact he (by nlinarith [h.positive x hx, h.positive y hy])

theorem Orbit.independent (ho : Orbit d J A ω) (hi : (d.kSq '' J).Infinite)
    {p q : ℝ[X]} (hz : ∀ l ∈ J, p.eval (d.kSq l) + η d ω l * q.eval (d.kSq l) = 0) :
    p = 0 ∧ q = 0 := by
  have he : p ^ 2 = (C (2 * A) * X - X ^ 2 - 1) * q ^ 2 := by
    apply eq_of_infinite_eval_eq
    apply hi.mono
    rintro _ ⟨l, hl, rfl⟩
    change eval _ _ = eval _ _
    rw [eval_pow, eval_mul, eval_sub, eval_sub, eval_mul, eval_C, eval_X,
      eval_pow, eval_X, eval_one, eval_pow, ← ho.sq hl]
    rw [eq_neg_of_add_eq_zero_left (hz l hl), neg_sq, mul_pow]
  have hneg (x : ℝ) (hx : x < 0) : p.eval x = 0 ∧ q.eval x = 0 := by
    have hh := congrArg (eval x) he
    simp only [eval_pow, eval_mul, eval_sub, eval_C, eval_X, eval_one] at hh
    have hf : 2 * A * x - x ^ 2 - 1 < 0 := by
      have ha : 0 < A := lt_trans zero_lt_one ho.large
      nlinarith [mul_neg_of_pos_of_neg ha hx]
    have hq : q.eval x = 0 := by
      by_contra hne
      exact (sq_nonneg _).not_gt (hh.trans_lt (mul_neg_of_neg_of_pos hf (sq_pos_of_ne_zero hne)))
    rw [hq, zero_pow (by decide : 2 ≠ 0), mul_zero] at hh
    exact ⟨sq_eq_zero_iff.mp hh, hq⟩
  constructor <;> apply eq_of_infinite_eval_eq <;> apply (Set.Iio_infinite (0 : ℝ)).mono
  · exact fun x hx => (hneg x hx).1.trans (eval_zero.symm)
  · exact fun x hx => (hneg x hx).2.trans (eval_zero.symm)

/-- Two polynomials representing K^10 times a row, reduced to degree one
in η = -k Dk / ω. The shift by ten covers the lowest term k^(-20) of raw Q₅.
Thus p[10+i] reads [2i,0] and q[10+i] reads -ω times [2i+1,1] in X151 Q. -/
structure Expansion (d : PressureData) (J : Set ℝ) (ω : ℝ) (F : ℝ → ℝ) where
  p : ℝ[X]
  q : ℝ[X]
  holds : ∀ l ∈ J, (d.kSq l) ^ 10 * F l = p.eval (d.kSq l) + η d ω l * q.eval (d.kSq l)

variable {F : ℝ → ℝ}

theorem Expansion.compare (t : Expansion d J ω F)
    (ho : Orbit d J A ω) (hi : (d.kSq '' J).Infinite) (p q : ℝ[X])
    (he : ∀ l ∈ J, F l = p.eval (d.kSq l) + η d ω l * q.eval (d.kSq l)) :
    t.p = X ^ 10 * p ∧ t.q = X ^ 10 * q := by
  suffices t.p - X ^ 10 * p = 0 ∧ t.q - X ^ 10 * q = 0 by
    exact ⟨sub_eq_zero.mp this.1, sub_eq_zero.mp this.2⟩
  apply ho.independent hi
  intro l hl
  have h := t.holds l hl
  rw [he l hl] at h
  simp only [eval_sub, eval_mul, eval_pow, eval_X]
  linear_combination -h

end

end QS.Quartic
