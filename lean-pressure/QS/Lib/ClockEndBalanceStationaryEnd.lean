module

public import QS.Lib.ClockEndBalanceStationaryRows
public import QS.Lib.ClockEndBalanceStationaryElim
public import QS.Lib.ClockEndBalanceStationaryTest
public import QS.Lib.ClockEndBalanceSignature
public import QS.Lib.ClockCurveExclusionCases
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

/-!
# Bounded spin after the stationary equations

Only three clock speeds remain. At the half-speed pole there are no
harmonics of degrees one and two or of index three. At three quarters
the leading third harmonic is determined.
-/

public section

namespace QS.ClockCurve.Curve

open ActiveClock Envelope Rates

variable {u : Curve} {w : EndPlace u} {s : ℚ} {t a b l m : ℂ}

theorem EndPlace.forbidden (v : EndPlace u) (hk : v.o u.k < 0) {j i d : ℕ}
    (hj : j ≤ 4) (hm : TransportPairs.slot j i)
    (ha : u.cosMode j i/u.k^d ∈ v.reg) (he : d*v.index u.k < i) :
    ¬u.present j i := by
  intro hp
  obtain ⟨hn,ho⟩ := (v.phase_exact hj hm hp).1
  have hh := (v.mem.mp ha).resolve_left (div_ne_zero hn (pow_ne_zero _ u.nk))
  rw [v.law.div hn (pow_ne_zero _ u.nk),ho,v.law.pow u.nk] at hh
  rw [EndPlace.index,← mul_div_assoc,div_lt_iff_of_neg v.pole] at he
  exact (not_le.mpr he) (sub_nonneg.mp hh)

theorem EndPlace.absent_at (v : EndPlace u) {j i d : ℕ}
    (hj : j ≤ 4) (hm : TransportPairs.slot j i) (ha : AtValue v (u.cosMode j i/u.k^d) 0)
    (he : d*v.index u.k = i) : ¬u.present j i := by
  intro hp
  obtain ⟨hn,ho⟩ := (v.phase_exact hj hm hp).1
  rw [AtValue,map_zero,sub_zero] at ha
  have hh := ha.resolve_left (div_ne_zero hn (pow_ne_zero _ u.nk))
  rw [v.law.div hn (pow_ne_zero _ u.nk),ho,v.law.pow u.nk] at hh
  rw [EndPlace.index,← mul_div_assoc,div_eq_iff v.pole.ne] at he
  rw [he,sub_self] at hh
  exact lt_irrefl _ hh

theorem Signed.growing (h : Signed w 1) : AtValue w u.x (-Complex.I*u.n) := by
  simpa only [EndPlace.rate,Rat.cast_neg,Rat.cast_one,mul_neg,mul_one,neg_mul] using h.hx

namespace Rates.Stationary

variable (f : Stationary w s t a b l m)
include f

/-- X152 fourier, stationary Q₄,C₄₂ entries at negative pilot matches. -/
theorem negative_rows (hs : s = -1) :
    (w.index u.k = 1/2 → 38*a+36 = 0 ∧ 7*a-36 = 0) ∧
    (w.index u.k = 1 → (48:ℂ) = 0) := sorry

/-- X152 fourier, stationary C₄₂ at third-harmonic matches. -/
theorem third_entries : ThirdTests (w.index u.k) s l m := sorry

theorem negative_pilots (hs : s = -1) : a = 0 ∧ b = 0 := by
  obtain ⟨h₁,h₂⟩ := f.negative_rows hs
  constructor
  · by_contra ha
    obtain ⟨ht,hu⟩ := h₁ (by linarith [f.pair.ma ha])
    have he : (1620:ℂ) = 0 := by linear_combination 7*ht-38*hu
    norm_num at he
  · by_contra hb
    have he := f.pair.mb hb
    rw [show w.index 1 = 0 by rw [EndPlace.index,w.law.one,zero_div]] at he
    have hh := h₂ (by linarith)
    norm_num at hh

theorem speeds (hN : testN = true) :
    s = 1 ∧ a = 0 ∧ (w.index u.k = 1/2 ∨ w.index u.k = 1 ∨ (w.index u.k = 3/4 ∧ m = 1/72)) := by
  have h : Signed w s := f.fit.signed
  exact eliminate (w.positive h.hk) h.sign f.pair.ma (fun hs => (f.negative_pilots hs).1) f.ml f.mm
    f.third_entries (f.second_eq f.negative_pilots pilot_leading hN)

theorem signature (hs : s = 1) (ha : a = 0) :
    u.Signature (1/2-w.index u.k : ℚ) ((w.index u.k)^2-4*w.index u.k/3+1/2 : ℚ) := by
  have hf := (finite w s t a b l m).u₀_read.mp (Point.q_bounded f.fit rfl)
  dsimp only [finite] at hf
  have hm := f.first_eq f.negative_pilots pilot_leading
  rw [hs,ha,Rat.cast_one] at hf hm
  apply real_signature
  · push_cast
    linear_combination hf/6
  · push_cast
    linear_combination hm/144

theorem half_absent (hr : w.index u.k = 1/2) (ha : a = 0) : u.NoEarly := by
  have h : Signed w s := f.fit.signed
  have hh := f.pair.ha
  rw [ha,mul_zero,mul_zero] at hh
  have hg := f.pair.hb.regular
  rw [mul_one] at hg
  have hm : u.cosMode 3 3/(u.k^4*1) ∈ w.reg := f.fit.hm.regular
  rw [mul_one] at hm
  refine ⟨w.absent_at (by decide : 1 ≤ 4)
    (by unfold TransportPairs.slot; decide : TransportPairs.slot 1 1) (d := 2) hh (by norm_num [hr]),
    w.forbidden h.hk (by decide : 2 ≤ 4)
    (by unfold TransportPairs.slot; decide : TransportPairs.slot 2 2) (d := 2) hg (by norm_num [hr]),
    w.forbidden h.hk (by decide : 3 ≤ 4)
    (by unfold TransportPairs.slot; decide : TransportPairs.slot 3 3) (d := 4) hm (by norm_num [hr])⟩

end Rates.Stationary

end QS.ClockCurve.Curve
