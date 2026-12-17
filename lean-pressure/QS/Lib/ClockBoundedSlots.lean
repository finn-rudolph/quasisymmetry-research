module

public import QS.Lib.ClockBoundedWaves
public import QS.Lib.ClockDiskInputBaseFive
public import QS.Lib.ClockDivergentSlots
import QS.Lib.ClockCurveExclusionShiftEval
import Mathlib.Tactic.IntervalCases

/-! The integer jet substitution for the actual disk variables.
The pilot numbering and the start of the slot proof follow X266's
`ClockDivergentSlots`. Here Y and all its derivatives are unscaled,
and both cubic pairs are retained outside the pilot. -/

@[expose] public section

namespace QS.ClockCurve.Curve.Bounded

open ActiveClock Packed IntegerJet Coeffs PressurePlace.DiskWeight Rates
open LaurentSeries TaylorField Pressure
open Divergent (pilot_eq)

noncomputable section

variable {u : Curve} {w : EndPlace u} {J : IntegerJet w 2 2} {t : ℂ}

def scaledPilot (u : Curve) := scaled waves u.k⁻¹ (Divergent.pilot u)
def scaledFour (u : Curve) := scaled waves u.k⁻¹ u.diskVars

theorem pilot_fixed {i : ℕ} (hl : 25 ≤ i) (hi : i < 39) :
    scaledPilot u i = c (env J t i) := by
  have he : grade waves i = 0 := by interval_cases i <;> rfl
  rw [scaledPilot,scaled,he,pow_zero,ite_eq_right (by omega),one_mul,one_mul,pilot_eq u (by omega)]
  interval_cases i <;> exact taylor_const _ _

theorem pilot_p (u : Curve) {i : ℕ} (hl : 5 ≤ i) (hi : i < 12) :
    scaledPilot u i = (derivative ℂ)^[i-5] u.p := by
  have he : grade waves i = 0 := by interval_cases i <;> rfl
  rw [scaledPilot,scaled,he,pow_zero,ite_eq_right (by omega),one_mul,one_mul,pilot_eq u (by omega)]
  have hh := jet_p u.d u.s (i-5) (by omega)
  rw [show 5+(i-5) = i by omega] at hh
  rw [hh,← Tilt.taylor_iter]
  rfl

theorem pilot_Y (u : Curve) {i : ℕ} (hl : 12 ≤ i) (hi : i < 19) :
    scaledPilot u i = (derivative ℂ)^[i-12] u.Y := by
  have he : grade waves i = 0 := by interval_cases i <;> rfl
  rw [scaledPilot,scaled,he,pow_zero,ite_eq_right (by omega),one_mul,one_mul,pilot_eq u (by omega)]
  have hh := jet_Y u.d u.s (i-12) (by omega)
  rw [show 12+(i-12) = i by omega] at hh
  rw [hh,← Tilt.taylor_iter]
  rfl

theorem common_slots (u : Curve) {i : ℕ}
    (hi : i < 23 ∨ (25 ≤ i ∧ i < 31) ∨ (35 ≤ i ∧ i < 39)) :
    scaledFour u i = scaledPilot u i ∧ disk i = pilot i := by
  have he : u.diskVars i = Divergent.pilot u i := by
    have hu : i < 39 := by omega
    interval_cases i <;> first | rfl | omega
  rw [scaledFour,scaledPilot,scaled,scaled,he]
  refine ⟨rfl,?_⟩
  have hu : i < 39 := by omega
  interval_cases i <;> first | rfl | omega

namespace Frame

variable (h : Frame J t)
include h

theorem basic (i : ℕ) (hi : i < 5) : J.Fits (env J t) (pilot i) (scaledPilot u i) := by
  interval_cases i
  · change J.Fits _ (scalar (const 1)) (u.k⁻¹^1*1*u.k)
    rw [pow_one,mul_one,inv_mul_cancel₀ u.nk]
    exact IntegerJet.Fits.one J _
  · change J.Fits _ (scalar (const 1)) (u.k⁻¹^0*(u.k⁻¹)⁻¹*jetVars u.d u.s 1)
    rw [show jetVars u.d u.s 1 = u.k⁻¹ from jet_k_inv u.hr u.hs,pow_zero,one_mul,inv_inv,
      mul_inv_cancel₀ u.nk]
    exact IntegerJet.Fits.one J _
  · change J.Fits _ (scalar (v 2)) (u.k⁻¹^0*1*jetVars u.d u.s 2)
    rw [pow_zero,one_mul,one_mul,jet_n]
    exact scalar_fits J (var _ 2)
  · change J.Fits _ (scalar (v 3)) (u.k⁻¹^0*1*jetVars u.d u.s 3)
    rw [pow_zero,one_mul,one_mul,jet_n_inv,← map_inv₀]
    exact scalar_fits J (var _ 3)
  · change J.Fits _ Bounded.tilt (u.k⁻¹^0*1*u.x)
    rw [pow_zero,one_mul,one_mul]
    exact h.tilt_fits

theorem modes (i : ℕ) (hl : 19 ≤ i) (hi : i < 25) :
    J.Fits (env J t) (pilot i) (scaledPilot u i) := by
  have hz := inactive_zero u.hr u.hs (by decide : 1 ≤ 4)
    (by unfold TransportPairs.slot; decide : TransportPairs.slot 1 1) h.absent
  interval_cases i
  · change J.Fits _ Coeffs.zero (u.k⁻¹^2*1*taylorAt (u.d.modes.a 1 1) u.s)
    rw [hz.1,mul_zero]
    exact zero_fits J _
  · change J.Fits _ Coeffs.zero (u.k⁻¹^2*1*taylorAt (u.d.modes.b 1 1) u.s)
    rw [hz.2,mul_zero]
    exact zero_fits J _
  · change J.Fits _ wave22 (u.k⁻¹^4*1*u.cosMode 2 2)
    rw [mul_one,show u.k⁻¹^4 = J.H^2 by rw [IntegerJet.H,inv_pow,inv_pow,← pow_mul]]
    exact h.cos22
  · change J.Fits _ sine22 (u.k⁻¹^4*1*u.sinMode 2 2)
    rw [mul_one,show u.k⁻¹^4 = J.H^2 by rw [IntegerJet.H,inv_pow,inv_pow,← pow_mul]]
    exact h.sin22
  all_goals
    change J.Fits _ Coeffs.zero (u.k⁻¹^6*1*0)
    rw [mul_zero]
    exact zero_fits J _

theorem pilot_fits (i : ℕ) (hi : i < 39) : J.Fits (env J t) (pilot i) (scaledPilot u i) := by
  by_cases h₅ : i < 5
  · exact h.basic i h₅
  by_cases h₁₂ : i < 12
  · rw [pilot_p _ (by omega) h₁₂,pilot,ite_eq_right (by omega),ite_eq_right (by omega),
      ite_eq_right (by omega),ite_eq_left h₁₂]
    exact h.p_fits _
  by_cases h₁₉ : i < 19
  · rw [pilot_Y _ (by omega) h₁₉,pilot,ite_eq_right (by omega),ite_eq_right (by omega),
      ite_eq_right (by omega),ite_eq_right h₁₂,ite_eq_left h₁₉]
    exact h.Y_fits _
  by_cases h₂₅ : i < 25
  · exact h.modes i (by omega) h₂₅
  rw [pilot_fixed (J := J) (t := t) (by omega) hi]
  have hs : pilot i = scalar (v i) := by unfold pilot; split_ifs <;> first | rfl | omega
  rw [hs]
  exact scalar_fits J (var _ i)

theorem cubic (i : ℕ) (hi : i = 23 ∨ i = 24 ∨ i = 40 ∨ i = 41) :
    J.Fits (env J t) (disk i) (scaledFour u i) := by
  have he : grade waves i = 6 := by rcases hi with (rfl|rfl|rfl|rfl) <;> rfl
  rw [scaledFour,scaled,he,ite_eq_right (by omega),mul_one,
    show u.k⁻¹^6 = J.H^3 by rw [IntegerJet.H,inv_pow,inv_pow,← pow_mul]]
  rcases hi with (rfl|rfl|rfl|rfl)
  · exact h.cos31
  · exact h.cos33
  · exact h.sin31
  · exact h.sin33

theorem four_fits (i : ℕ) (hi : i < 48) : J.Fits (env J t) (disk i) (scaledFour u i) := by
  by_cases hc : i < 23 ∨ (25 ≤ i ∧ i < 31) ∨ (35 ≤ i ∧ i < 39)
  · rw [(common_slots u hc).1,(common_slots u hc).2]
    exact h.pilot_fits _ (by omega)
  by_cases hw : i = 23 ∨ i = 24 ∨ i = 40 ∨ i = 41
  · exact h.cubic i hw
  have ht : i = 31 ∨ i = 32 ∨ i = 33 ∨ i = 34 ∨ i = 39 ∨ i = 42 ∨ i = 43 ∨
      i = 44 ∨ i = 45 ∨ i = 46 ∨ i = 47 := by omega
  have he : grade waves i = 0 := by
    rcases ht with (rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl) <;> rfl
  rw [scaledFour,scaled,he,ite_eq_right (by omega),pow_zero,one_mul,one_mul]
  rcases ht with (rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl)
  · exact zero_fits J _
  · exact zero_fits J _
  · exact zero_fits J _
  · exact zero_fits J _
  · exact scalar_fits J (var _ 39)
  · exact h.p_fits 7
  · exact h.Y_fits 7
  all_goals
    change J.Fits _ (scalar (v _)) (taylorAt _ _)
    rw [PressureRowModel.vars,taylor_const]
    exact scalar_fits J (var _ _)

theorem wide_fits (i : ℕ) (hi : i < 50) :
    J.Fits (env J t) (disk i) (scaled waves u.k⁻¹ u.diskVars8 i) := by
  by_cases hl : i < 48
  · have he : u.diskVars8 i = u.diskVars i := by unfold diskVars8; split <;> first | omega | rfl
    rw [scaled,he]
    exact h.four_fits i hl
  have he : grade waves i = 0 := by interval_cases i <;> rfl
  rw [scaled,he,ite_eq_right (by omega),pow_zero,one_mul,one_mul]
  interval_cases i
  · exact h.p_fits 8
  · exact h.Y_fits 8

theorem five_fits (i : ℕ) (hi : i < 66) :
    J.Fits (env J t) (disk i) (scaled waves u.k⁻¹ (omit4 u.diskVars10) i) := by
  by_cases hl : i < 50
  · rw [scaled,omit4,ite_eq_right (show ¬(61 ≤ i ∧ i ≤ 64) by omega)]
    unfold diskVars10
    rw [ite_eq_left hl]
    exact h.wide_fits i hl
  by_cases hz : 61 ≤ i ∧ i ≤ 64
  · have he : disk i = Coeffs.zero := by
      obtain ⟨hl,hu⟩ := hz
      interval_cases i <;> rfl
    rw [scaled,omit4,ite_eq_left hz,mul_zero,he]
    exact zero_fits J _
  have he : grade waves i = 0 := by interval_cases i <;> first | rfl | omega
  rw [scaled,he,ite_eq_right (by omega),pow_zero,one_mul,one_mul,omit4,ite_eq_right hz]
  by_cases hu : i < 54
  · interval_cases i
    · exact h.p_fits 9
    · exact h.Y_fits 9
    · exact h.p_fits 10
    · exact h.Y_fits 10
  have hd : disk i = scalar (v i) := by unfold disk; split_ifs <;> first | omega | rfl
  have hx : u.diskVars10 i = c (env J t i) := by interval_cases i <;> first | rfl | omega
  rw [hd,hx]
  exact scalar_fits J (var _ i)

end Frame

end

end QS.ClockCurve.Curve.Bounded
