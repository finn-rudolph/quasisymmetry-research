module

public import QS.Lib.ClockBoundedWaves
import Mathlib.Tactic.Ring

/-! The projected wave equations come from the scaled oscillator itself.
They constrain only the coefficients where its frequency is nonresonant. -/

public section

namespace QS.ClockCurve.Curve.Bounded

open ActiveClock Packed IntegerJet Coeffs LaurentSeries IntermediateField TaylorField

variable {u : Curve} {w : EndPlace u} {J : IntegerJet w 2 2} {t : ℂ}

theorem scaled_D (J : IntegerJet w 2 2) {j q : ℕ} (hj : j ≤ 4) (hm : TransportPairs.slot j q) :
    derivative ℂ (J.H^j*u.cosMode j q) + c (2*(j:ℂ))*(u.P*(J.H^j*u.cosMode j q)) +
      c (q*u.n)*(J.H^j*u.sinMode j q) = 0 := by
  have hd : derivative ℂ (u.cosMode j q) = -c (q*u.n)*u.sinMode j q :=
    (oscillator_D u.hr u.hs hj hm).1
  have hp : derivative ℂ (J.H^j) = -c (2*(j:ℂ))*u.P*J.H^j := by
    cases j with
    | zero => rw [pow_zero,derivative_one,Nat.cast_zero,mul_zero,map_zero,neg_zero,zero_mul,zero_mul]
    | succ i =>
      rw [derivative_pow,J.H_D,pow_succ]
      simp only [map_neg,map_mul,map_natCast,Nat.cast_ofNat,Nat.cast_succ,map_ofNat,map_add,map_one]
      ring
  rw [derivative_mul,hp,hd]
  ring

theorem Frame.osc_eq (h : Frame J t) {j q : ℕ} (hj : j ≤ 4) (hm : TransportPairs.slot j q)
    {p : Coeffs} (hc : J.Fits (env J t) p (J.H^j*u.cosMode j q))
    (hs : J.Fits (env J t) (byConst (Packed.neg (v 0)) p) (J.H^j*u.sinMode j q))
    {l : ℕ} (hl : l ≤ 2) :
    Gives (env J t) (osc j q p l) 0 := by
  have hd := hc.deriv (mul_mem (pow_mem J.alg j) (u.modes hj hm).1) h.speed_fits
  have hp := (h.speed_fits.mul hc).byConst (num (env J t) (2*j))
  have hn := hs.byConst ((num (env J t) q).mul (var _ 2))
  have hh := ((hd.add hp).add hn).get l hl
  rw [Int.cast_mul,Int.cast_ofNat,Int.cast_natCast,Int.cast_natCast,
    show env J t 2 = u.n from rfl,scaled_D _ hj hm,J.high (Higher.zero _ _)] at hh
  exact hh

end QS.ClockCurve.Curve.Bounded
