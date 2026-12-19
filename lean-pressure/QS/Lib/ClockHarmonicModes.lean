module

public import QS.Lib.ClockHarmonicReflection
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! No change of origin. Resolve a pair relative to V using its own
complex amplitude divided by the nonzero amplitude of V. -/

@[expose] public section

namespace QS.ClockCurve.Curve.Harmonic

open TaylorField ActiveClock Rational
open scoped ComplexConjugate

noncomputable section

def re (u : Curve) (U : ℂ) (j m : ℕ) : ℂ := (2 * u.amp j m / U).re
def im (u : Curve) (U : ℂ) (j m : ℕ) : ℂ := (2 * u.amp j m / U).im

variable {u : Curve} {U b : ℂ}

theorem resolve {j m : ℕ} (hj : j ≤ 4) (hm : TransportPairs.slot j m)
    (h : u.Conic b) (hn : U ≠ 0) (hv : u.V = c U * u.z ^ m) :
    u.cosMode j m = c (re u U j m) * (u.K - c u.meanAt) + c (im u U j m) * (u.K * S u) ∧
    u.sinMode j m = c (im u U j m) * (u.K - c u.meanAt) - c (re u U j m) * (u.K * S u) := by
  let R := c (re u U j m)
  let T := c (im u U j m)
  let X := u.K - c u.meanAt
  let Y := u.K * S u
  have hw : u.cosMode j m + c Complex.I * u.sinMode j m = (R + T*c Complex.I)*u.V := by
    have hr : R + T*c Complex.I = c (2 * u.amp j m / U) := by
      rw [← Complex.re_add_im (2 * u.amp j m / U),map_add,map_mul]
      rfl
    rw [hr,hv,← mul_assoc,← map_mul,div_mul_cancel₀ _ hn,u.plus hj hm]
  have hw' := congrArg laurentConj hw
  have hR : laurentConj R = R := conj_real _
  have hT : laurentConj T = T := conj_real _
  have hv₁ : u.V = X - c Complex.I * Y := by unfold X Y; rw [V,h.mean,AS]; ring
  have hv₂ : laurentConj u.V = X + c Complex.I * Y := by
    unfold X Y; rw [u.cV,h.mean,AS]; ring
  rw [map_add,map_mul,map_mul,map_add,map_mul,hR,hT,hv₂,conj_c,Complex.conj_I,map_neg,
    cosMode,sinMode,conj_jet,conj_jet,← cosMode,← sinMode] at hw'
  rw [hv₁] at hw
  have hi : c Complex.I ^ 2 = -1 := by rw [← map_pow,Complex.I_sq,map_neg,map_one]
  constructor
  · change _ = R*X + T*Y
    apply mul_left_cancel₀ two_ne
    linear_combination hw + hw' - 2*T*Y*hi
  · change _ = T*X - R*Y
    apply mul_left_cancel₀ (mul_ne_zero two_ne ((map_ne_zero c).mpr Complex.I_ne_zero))
    linear_combination hw - hw'

theorem inactive {j m : ℕ} (hj : j ≤ 4) (hm : TransportPairs.slot j m)
    (h : ¬u.present j m) : u.cosMode j m = 0 ∧ u.sinMode j m = 0 :=
  inactive_zero u.hr u.hs hj hm h

/-- Antiperiodicity is a statement about rational functions of z.
Any representation of the indicated cosine in K,S suffices. -/
theorem odd (h : u.Conic 0) (hv : u.V = c U * u.z ^ 2)
    {P Q : Polynomial ℂ} {a : ℂ} (ha : a ≠ 0)
    (he : u.K^32 * (c a * u.cosMode 3 1) =
      Polynomial.aeval u.K P + S u * Polynomial.aeval u.K Q) :
    u.cosMode 3 1 = 0 ∧ u.sinMode 3 1 = 0 := by
  have hn : Transcendental ℂ (-u.z) := tr_deriv (by
    rw [map_neg,u.Dz]
    exact neg_ne_zero.mpr (mul_ne_zero ((map_ne_zero c).mpr
      (mul_ne_zero Complex.I_ne_zero u.nn)) u.nz))
  let f := substAt u.phase.tr
  let g := substAt hn
  have hz : Link f g u.z (-u.z) := ⟨X₀,subst_X _,subst_X _⟩
  have hV : Link f g u.V u.V := by
    rw [hv]
    apply (Link.const f g U).mul
    simpa only [show (-u.z)^2 = u.z^2 by ring] using hz.pow 2
  have hw : Link f g (laurentConj u.V) (laurentConj u.V) := by
    rw [hv,map_mul,map_pow,u.phase.star,conj_c,inv_pow]
    have ht := (Link.const f g (conj U)).div (hz.pow 2)
    simpa only [show (-u.z)^2 = u.z^2 by ring,div_eq_mul_inv] using ht
  have hF : Link f g u.F u.F := h.mean.symm ▸ Link.const _ _ _
  have hK := (((hV.add hw).div (Link.const f g 2)).add hF)
  rw [map_ofNat,← (coord u).1] at hK
  have hS := (hw.sub hV).div (((Link.const f g 2).mul (Link.const f g Complex.I)).mul hK)
  rw [map_ofNat,← (coord u).2] at hS
  have hE := (hK.poly P).add (hS.mul (hK.poly Q))
  rw [← he] at hE
  have hm : TransportPairs.slot 3 1 := by unfold TransportPairs.slot; decide
  have hC : Link f g (u.cosMode 3 1) (-u.cosMode 3 1) := by
    have hr := ((Link.const f g (2*u.amp 3 1)).mul (hz.pow 1)).add
      ((Link.const f g (2*conj (u.amp 3 1))).div (hz.pow 1))
    have ht : 2 * u.cosMode 3 1 = c (2*u.amp 3 1)*u.z^1 + c (2*conj (u.amp 3 1))/u.z^1 := by
      rw [div_eq_mul_inv,← inv_pow,← u.plus (by decide) hm,← u.minus (by decide) hm]
      ring
    have hr' := hr.div (Link.const f g 2)
    have h2 := two_ne
    rw [map_ofNat,← ht,mul_div_cancel_left₀ _ h2] at hr'
    have heq : (c (2*u.amp 3 1)*(-u.z)^1 + c (2*conj (u.amp 3 1))/(-u.z)^1)/2 = -u.cosMode 3 1 := by
      rw [pow_one,show c (2*conj (u.amp 3 1))/(-u.z) = -(c (2*conj (u.amp 3 1))/u.z) by field_simp [u.nz]]
      apply (div_eq_iff h2).mpr
      rw [pow_one] at ht
      linear_combination ht
    rwa [heq] at hr'
  have ht := (hK.pow 32).mul ((Link.const f g a).mul hC)
  rw [show u.K^32 * (c a * -u.cosMode 3 1) = -(u.K^32 * (c a * u.cosMode 3 1)) by ring] at ht
  have hz' := ht.neg_zero hE
  have h₀ := (mul_eq_zero.mp ((mul_eq_zero.mp hz').resolve_left
    (pow_ne_zero _ u.nK))).resolve_left ((map_ne_zero c).mpr ha)
  have hd : LaurentSeries.derivative ℂ (u.cosMode 3 1) =
      -c ((1 : ℕ) * u.n) * u.sinMode 3 1 := (oscillator_D u.hr u.hs (by decide) hm).1
  rw [h₀,map_zero,Nat.cast_one,one_mul] at hd
  exact ⟨h₀,(mul_eq_zero.mp hd.symm).resolve_left (neg_ne_zero.mpr u.cn)⟩

end
end QS.ClockCurve.Curve.Harmonic
