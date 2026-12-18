module

public import QS.Lib.ClockBoundedAxis
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scale a pair of degree j by hʲ. The returning part has order
strictly above j, so through degree two every retained sine is −i
times the cosine. We keep the second coefficient of the unmatched
(3,1) pair, even at its half-speed resonance. -/

public section

namespace QS.ClockCurve.Curve.Bounded

open ActiveClock Packed IntegerJet Coeffs MomentField IntermediateField
open Divergent (seed)

variable {u : Curve} {w : EndPlace u} {J : IntegerJet w 2 2} {t : ℂ}

theorem slot22 : TransportPairs.slot 2 2 := by unfold TransportPairs.slot; decide
theorem slot31 : TransportPairs.slot 3 1 := by unfold TransportPairs.slot; decide
theorem slot33 : TransportPairs.slot 3 3 := by unfold TransportPairs.slot; decide

theorem single_shift (J : IntegerJet w 2 2) {y : Ser}
    (hy : y ∈ u.E) (hr : y ∈ w.reg) : J.Good (J.H*y) := by
  apply J.order_two (a := 0) (mul_mem J.alg hy)
  rw [map_zero,sub_zero]
  have h := w.law.ge_mul (OrdGe.of_eq J.order) (w.mem.mp hr)
  rwa [add_zero,IntegerJet.ord,Nat.cast_ofNat] at h

theorem shifted {X : ℕ → ℂ} {i : ℕ} {y : Ser} (hy : y ∈ u.E) (hr : y ∈ w.reg)
    (h₁ : X i = J.coeff 1 (J.H*y))
    (h₂ : X (i+1) = J.coeff 2 (J.H*y)) :
    J.Fits X (seed zeroP i) (J.H*y) := by
  refine ⟨single_shift J hy hr,fun j hj => ?_⟩
  interval_cases j
  · rw [J.shift_zero hr]
    exact nil_gives _
  · rw [← h₁]; exact var X _
  · rw [← h₂]; exact var X _

theorem returning {j q : ℕ} (hj : j ≤ 4) (hm : TransportPairs.slot j q) :
    w.small (u.sinMode j q + c Complex.I*u.cosMode j q) := by
  have he : u.sinMode j q+c Complex.I*u.cosMode j q =
      c Complex.I*(u.cosMode j q-c Complex.I*u.sinMode j q) := by
    linear_combination u.sinMode j q*ci_sq
  rw [he,u.minus hj hm]
  obtain ⟨i,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (Nat.ne_of_gt hm.1)
  rw [pow_succ]
  convert (w.small_inv w.pole).mul (w.reg.mul_mem (w.const Complex.I)
    (w.reg.mul_mem (w.const (2 * (starRingEnd ℂ) (u.amp j (i+1)))) (w.reg.pow_mem (w.inv_mem w.pole.le) i))) using 1
  ring

theorem polarized {j q : ℕ} (hl : 2 ≤ j) (hj : j ≤ 4) (hm : TransportPairs.slot j q)
    {p : Coeffs} (hc : J.Fits (env J t) p (J.H^j*u.cosMode j q)) :
    J.Fits (env J t) (byConst (Packed.neg (v 0)) p) (J.H^j*u.sinMode j q) := by
  have hh := Higher.mul_ge (returning (w := w) hj hm) w.law (w.law.ge_pow (OrdGe.of_eq J.order) j)
  rw [zero_add,show (u.sinMode j q+c Complex.I*u.cosMode j q)*J.H^j =
    J.H^j*u.sinMode j q+c Complex.I*(J.H^j*u.cosMode j q) by ring] at hh
  have he := hh.mono (mul_le_mul_of_nonneg_right
    (show (2:ℚ) ≤ j by exact_mod_cast hl) J.positive.le)
  constructor
  · have hs : J.Good (J.H^j*u.sinMode j q+c Complex.I*(J.H^j*u.cosMode j q)) :=
      ⟨0,0,_,he.mono J.bounds.2.le,by simp⟩
    have ha := hs.add ((J.fixed (-Complex.I)).mul hc.good)
    rw [map_neg] at ha
    convert ha using 1
    ring
  intro l hl
  have hs := J.high (j := l) (he.mono (mul_le_mul_of_nonneg_right
    (show (l:ℚ) ≤ 2 by exact_mod_cast hl) J.positive.le))
  rw [J.add,J.mul_c] at hs
  rw [eq_neg_of_add_eq_zero_left hs,← neg_mul]
  exact (var _ 0).neg.mul (hc.get l hl)

namespace Frame

variable (h : Frame J t)
include h

theorem cos22 : J.Fits (env J t) wave22 (J.H^2*u.cosMode 2 2) := by
  have he : J.H^2*u.cosMode 2 2 = J.H*(u.cosMode 2 2/u.k^2) := by
    rw [pow_two,mul_assoc,IntegerJet.H,div_eq_inv_mul]
  rw [he]
  apply shifted (i := 11) (div_mem (u.modes (by decide) slot22).1 (pow_mem u.state.1 2)) h.second
  all_goals rw [← he]; rfl

theorem cos33 : J.Fits (env J t) wave33 (J.H^3*u.cosMode 3 3) := by
  have he : J.H^3*u.cosMode 3 3 = J.H*(u.cosMode 3 3/u.k^4) := by
    rw [pow_succ',mul_assoc,IntegerJet.H,inv_pow,← pow_mul,div_eq_inv_mul]
  rw [he]
  apply shifted (i := 15) (div_mem (u.modes (by decide) slot33).1 (pow_mem u.state.1 4)) h.third
  all_goals rw [← he]; rfl

theorem cos31 : J.Fits (env J t) wave31 (J.H^3*u.cosMode 3 1) := by
  have hd : (1:ℚ) ≤ 2*w.index u.k := by linarith [h.lower]
  have hr := w.mode_regular (by decide) slot31 (d := 2) (by simpa using hd)
  have he : J.H^3*u.cosMode 3 1 = J.H*(J.H*(u.cosMode 3 1/u.k^2)) := by
    rw [pow_succ',pow_two,mul_assoc,mul_assoc,IntegerJet.H,div_eq_inv_mul]
  have hg := single_shift J (div_mem (u.modes (by decide) slot31).1 (pow_mem u.state.1 2)) hr
  rw [he]
  refine ⟨J.good_H.mul hg,fun j hj => ?_⟩
  interval_cases j
  · rw [J.shift_zero hg.reg]
    exact nil_gives _
  · rw [J.shift,J.shift_zero hr]
    exact nil_gives _
  · rw [← he]
    exact var _ 19

theorem sin22 : J.Fits (env J t) sine22 (J.H^2*u.sinMode 2 2) :=
  polarized le_rfl (by decide) slot22 h.cos22

theorem sin33 : J.Fits (env J t) sine33 (J.H^3*u.sinMode 3 3) :=
  polarized (by decide) (by decide) slot33 h.cos33

theorem sin31 : J.Fits (env J t) sine31 (J.H^3*u.sinMode 3 1) :=
  polarized (by decide) (by decide) slot31 h.cos31

end Frame

end QS.ClockCurve.Curve.Bounded
