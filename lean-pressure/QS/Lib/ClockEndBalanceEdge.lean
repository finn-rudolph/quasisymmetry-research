module

public import QS.Lib.ClockEndBalanceFast
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

/-!
# One degree lower at a divergent pole

Write the two residual equations in the same units, multiplying the
second by −3/J. The direct inputs from harmonics 1 and 3 have different
ratios. Only the index-three term on the positive branch can cancel a
nonzero residual.
-/

@[expose] public section

namespace QS.ClockCurve.Curve.Rates

noncomputable section

def Edge (r s : ℚ) (d : ℂ) :=
  ∃ l m : ℂ, (l ≠ 0 → 4*r = 1) ∧ (m ≠ 0 → 4*r = 3) ∧
    d+l+m = 0 ∧ d+3*s*l+s*m = 0

theorem Edge.reduce {r s : ℚ} {d : ℂ} (h : Edge r s d) (hs : s = 1 ∨ s = -1) :
    d = 0 ∨ r*s = 3/4 := by
  obtain ⟨l,m,hl,hm,h₁,h₂⟩ := h
  by_cases h : l = 0
  · subst l
    by_cases e : m = 0
    · left
      simpa [e] using h₁
    rcases hs with hs|hs
    · right
      rw [hs]
      linarith [hm e]
    · left
      rw [hs,Rat.cast_neg,Rat.cast_one] at h₂
      linear_combination (h₁+h₂)/2
  have e : m = 0 := by by_contra e; linarith [hl h,hm e]
  subst m
  left
  rcases hs with hs|hs
  · rw [hs,Rat.cast_one] at h₂
    linear_combination (3*h₁-h₂)/2
  · rw [hs,Rat.cast_neg,Rat.cast_one] at h₂
    linear_combination (3*h₁+h₂)/4

variable {u : Curve} {w : EndPlace u} {s : ℚ} {t a b : ℂ}

namespace Fast

variable (h : Fast w s t a b)
include h

/-- X152 C §5. First match at speed 1/2 after the leading G pivot. -/
theorem first_raw (hs : s = 1) (hr : w.index u.k = 1/2) (ha : a ≠ 0)
    (he : a = 2*t^2+1/2) : -3*u.n^3/20 = 0 := sorry

/-- X152 C §5. Leading residual after the second pilot match. -/
theorem second_raw (hs : s = 1) (hr : w.index u.k = 2/3) (ha : a = 0) (hb : b ≠ 0)
    (he : 3*b = t*(t^2+1)) :
    4*u.n^3*(t^2+1)*(6*t^2+1)/135 = 0 := sorry

/-- X152 C §5. The order-one C₄₂,C₄₃ residuals with no leading
pilot match. At signed speed −1 the opposite polarization may itself
contribute at this order. -/
theorem unmatched_raw (ha : a = 0) (hb : b = 0) (hr : w.index u.k*s ≠ 1)
    (hr' : w.index u.k*s ≠ 2) (he : 9*(w.index u.k:ℂ)*s + 2*t^2 - 4 = 0) :
    (w.index u.k*s = -1 ∧ (u.present 1 1 ∨ u.present 2 2)) ∨
    Edge (w.index u.k) s (4*u.n^3*(t^2+1)*(32*t^2-1)*(2*t^2+5)^2/3645) := sorry

theorem no_first : a = 0 := by
  by_contra ha
  have hr : w.index u.k = 1/2 := by linarith [h.pair.ma ha]
  have hs := h.sign.sign.resolve_right (fun e => ha (h.eqs.negative e).1)
  have hb : b = 0 := by by_contra e; linarith [h.pair.mb e]
  have hc := h.eqs.c
  rw [column,hr,hs,hb,mul_zero,sub_zero] at hc
  have he := (mul_eq_zero.mp hc).resolve_left h.nt
  push_cast at he
  have hf : a = 2*t^2+1/2 := by linear_combination -2*he
  exact (div_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 3 u.nn)) (by norm_num))
    (h.first_raw hs hr ha hf)

theorem matched_second (hb : b ≠ 0) : s = 1 ∧ w.index u.k = 2/3 ∧ t^2 = -1/6 := by
  obtain ⟨hs,hr,he⟩ := h.eqs.fast_matched hb rfl rfl
  have hm := h.second_raw hs hr h.no_first hb he
  have ht : t^2+1 ≠ 0 := by
    intro ht
    rw [ht,mul_zero] at he
    exact hb ((mul_eq_zero.mp he).resolve_left (by norm_num))
  have hp := (div_eq_zero_iff.mp hm).resolve_right (by norm_num)
  have hq := (mul_eq_zero.mp hp).resolve_left (mul_ne_zero (mul_ne_zero (by norm_num)
    (pow_ne_zero 3 u.nn)) ht)
  exact ⟨hs,hr,by linear_combination hq/6⟩

theorem table (hb : b = 0) (hr : w.index u.k*s ≠ 1) :
    (w.index u.k*s = -1 ∧ t^2 = 13/2 ∧ (u.present 1 1 ∨ u.present 2 2)) ∨
    (w.index u.k*s = 3/4 ∧ t^2 = -11/8) ∨
    (w.index u.k*s = 2/3 ∧ t^2 = -1) ∨
    (w.index u.k*s = 7/16 ∧ t^2 = 1/32) := by
  have ha := h.no_first
  have he := h.mismatch hr ha hb
  have hc : 9*((w.index u.k*s:ℚ):ℂ)+2*t^2-4 = 0 := by rw [Rat.cast_mul,← mul_assoc]; exact he
  rcases h.unmatched_raw ha hb hr h.nonresonance he with ⟨h₁,h₂⟩|h₃
  · rw [h₁] at hc
    push_cast at hc
    exact Or.inl ⟨h₁,by linear_combination hc/2,h₂⟩
  right
  rcases h₃.reduce h.sign.sign with hv|h₁
  swap
  · rw [h₁] at hc
    push_cast at hc
    exact Or.inl ⟨h₁,by linear_combination hc/2⟩
  right
  have ht : 2*t^2+5 ≠ 0 := by
    intro hx
    apply hr
    have hy : ((w.index u.k*s:ℚ):ℂ) = 1 := by linear_combination (hc-hx)/9
    exact_mod_cast hy
  have hm := (mul_eq_zero.mp ((div_eq_zero_iff.mp hv).resolve_right (by norm_num))).resolve_right
    (pow_ne_zero 2 ht)
  rcases mul_eq_zero.mp hm with ha'|hb'
  · have hu := (mul_eq_zero.mp ha').resolve_left (mul_ne_zero (by norm_num) (pow_ne_zero 3 u.nn))
    have hf : ((w.index u.k*s:ℚ):ℂ) = ((2/3:ℚ):ℂ) := by
      push_cast
      linear_combination (he-2*hu)/9
    exact Or.inl ⟨Rat.cast_injective hf,by linear_combination hu⟩
  have hf : ((w.index u.k*s:ℚ):ℂ) = ((7/16:ℚ):ℂ) := by
    push_cast
    linear_combination he/9-hb'/144
  exact Or.inr ⟨Rat.cast_injective hf,by linear_combination hb'/32⟩

end Fast

end

end QS.ClockCurve.Curve.Rates
