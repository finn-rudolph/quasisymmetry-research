module

public import QS.Lib.ClockEndBalanceStationaryEnd
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

/-!
# The bounded-spin branch

Riccati is resonant at unit clock speed. After proving that the scaled
tilt correction is regular, take its derivative at the place. This gives
a zero spin residue directly.
-/

public section

namespace QS.ClockCurve.Curve

open ActiveClock LaurentSeries Envelope Rates Rates.Stationary

variable {u : Curve} {w : EndPlace u} {t : ℂ}

theorem Signed.full_zero (h : Signed w 1) (hr : w.index u.k = 1) (ht : AtValue w u.Y t) :
    t = 0 := by
  have hc := w.correction_bound h.hk h.growing (y := 1) one_ne_zero
    (one_mem u.E) w.law.one.le (by rw [div_one]; exact ht.regular)
    (by rw [hr,show w.index 1 = 0 by rw [EndPlace.index,w.law.one,zero_div]]; norm_num)
  obtain ⟨z,hz⟩ := w.value (EndPlace.correction_mem (one_mem u.E)) hc
  have hh := w.drift_val h.growing (y := 1) one_ne_zero (one_mem u.E)
  rw [hr,show w.index 1 = 0 by rw [EndPlace.index,w.law.one,zero_div],
    show (2*1-0-2:ℚ) = 0 by norm_num,EndPlace.rate,Rat.cast_zero,mul_zero] at hh
  have h₁ := (hz.D (EndPlace.correction_mem (one_mem u.E))).sub (hh.mul hz)
  rw [correction_D u one_ne_zero,inv_one,mul_one,div_one,zero_mul,sub_zero] at h₁
  have hK : AtValue w u.K⁻¹ 0 := by rw [AtValue,map_zero,sub_zero]; exact w.inv_K h.hk
  have h₂ := ((AtValue.fixed w (2*u.n)).mul ht).sub (((AtValue.fixed w u.n).pow 2).mul hK)
  rw [map_mul,map_ofNat,mul_zero,sub_zero] at h₂
  exact (mul_eq_zero.mp (h₂.unique h₁)).resolve_left (mul_ne_zero two_ne_zero u.nn)

namespace Rates.Stationary

variable {a b l m : ℂ} (f : Stationary w 1 t a b l m)
include f

theorem spin_value : AtValue w u.Y t := by
  have ht := f.fit.spin 0
  change AtValue w (u.Y/1) t at ht
  rwa [div_one] at ht

theorem half_profile (hr : w.index u.k = 1/2) (ha : a = 0) : u.Signature 0 (1/12) := by
  have hh := f.signature rfl ha
  norm_num [hr] at hh ⊢
  exact hh

theorem full_profile (hr : w.index u.k = 1) (ha : a = 0) : u.Signature (-1/2) (1/6) := by
  have hh := f.signature rfl ha
  norm_num [hr] at hh ⊢
  exact hh

theorem three_quarters_profile (hr : w.index u.k = 3/4) (ha : a = 0) :
    u.Signature (-1/4) (1/16) := by
  have hh := f.signature rfl ha
  norm_num [hr] at hh ⊢
  exact hh

/-- X152 I §4, direct degree-four terms and the h³ constraint at
half speed. Here h=1/K. -/
theorem half_quartics (hr : w.index u.k = 1/2) (hp : u.Signature 0 (1/12))
    (hn : u.NoEarly) : u.present 4 2 ∧ ¬u.present 4 4 := sorry

/-- X152 I §4, h³ combination 2 C₅₂ − 3i C₅₃. -/
theorem three_quarters_raw (hr : w.index u.k = 3/4) (hp : u.Signature (-1/4) (1/16))
    (hm : m = 1/72) : 5*u.n^3/96 = 0 := sorry

/-- X152 B1, order 1/2 of the data normalized by h=1/K at unit speed. -/
theorem full_half_power (hr : w.index u.k = 1) (hp : u.Signature (-1/2) (1/6))
    (hz : t = 0) : ¬u.present 1 1 ∧ ¬u.present 3 3 := sorry

/-- X152 I §4, matched h² cosine of degree four and index four. -/
theorem full_quartic (hr : w.index u.k = 1) (hp : u.Signature (-1/2) (1/6)) (hz : t = 0)
    (hn : ¬u.present 1 1 ∧ ¬u.present 3 3) : ¬u.present 4 4 := sorry

theorem classify (hN : testN = true) :
    (u.Half ∧ w.index u.k = 1/2) ∨ (u.Matched ∧ w.index u.k = 1) := by
  obtain ⟨_,ha,hr⟩ := f.speeds hN
  rcases hr with hr|hr|⟨hr,hm⟩
  · have hp := f.half_profile hr ha
    have hn := f.half_absent hr ha
    exact Or.inl ⟨⟨hp,hn,f.half_quartics hr hp hn⟩,hr⟩
  · have hp := f.full_profile hr ha
    have hz := (show Signed w 1 from f.fit.signed).full_zero hr f.spin_value
    have hn := f.full_half_power hr hp hz
    exact Or.inr ⟨⟨hp,hn.1,hn.2,f.full_quartic hr hp hz hn⟩,hr⟩
  have hh := f.three_quarters_raw hr (f.three_quarters_profile hr ha) hm
  exact absurd hh (div_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 3 u.nn)) (by norm_num))

end Rates.Stationary

theorem EndPlace.stationary_parameters (v : EndPlace u)
    (hD : Envelope.stable 23 Level.d tailD = true) (hN : testN = true)
    (hk : v.o u.k < 0) (ht : u.T ∈ v.reg) :
    v.small (u.x-c (-Complex.I*u.n)) ∧
    ((u.Half ∧ v.index u.k = 1/2) ∨ (u.Matched ∧ v.index u.k = 1)) := by
  obtain ⟨s,h⟩ := v.sign_exists hk
  obtain ⟨t,a,b,l,m,f⟩ := stationary h (v.Y_mem hk ht) hD
  obtain ⟨rfl,_⟩ := f.speeds hN
  exact ⟨h.growing,f.classify hN⟩

end QS.ClockCurve.Curve
