module

public import QS.Lib.ClockEndBalanceBoundedCore
import QS.Lib.ClockBoundedApply
import QS.Lib.ClockBoundedCheck
import QS.Proofs.ClockDiskInputFive
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

/-! The fifth-order tests in the bounded-spin branch of X152 I §4. -/

public section

namespace QS.ClockCurve.Curve

open ActiveClock LaurentSeries Envelope Rates Rates.Stationary

variable {u : Curve} {w : EndPlace u} {t : ℂ}

namespace Rates.Stationary

variable {a b l m : ℂ} (f : Stationary w 1 t a b l m)
include f

/-- X152 I §4, direct term of h⁵ C₅₄ at h¹, h=1/K. -/
theorem half_four_raw (h6 : u.lvl = 4) (hr : w.index u.k = 1/2) (hp : u.Signature 0 (1/12)) (hn : u.NoEarly)
    (J : IntegerJet w 2 2) (hj : J.Ready u.Y)
    {v : ℂ} (hv : AtValue w (u.cosMode 4 4/u.k^8) v) : -2*Complex.I*v/3 = 0 := by
  -- The omitted C₅₂ column detects the same amplitude directly.
  exact Bounded.half_four Bounded.width Bounded.tests
    ⟨h6, u.base_five PressurePlace.Quintic.five_identity⟩ f hr hp hn.1 hj hv

/-- X152 I §4, h³ pivots for the index-two degree-four amplitude
and the last constraint in C₅₂. Here t is the unscaled Y residue. -/
theorem half_two_raw (h6 : u.lvl = 4) (hr : w.index u.k = 1/2) (hp : u.Signature 0 (1/12)) (hn : u.NoEarly)
    (J : IntegerJet w 2 2) (hj : J.Ready u.Y)
    (hh : ¬u.present 4 4) {v : ℂ} (hv : AtValue w (u.cosMode 4 2/u.k^4) (Complex.I*(u.n^3*v))) :
    let d := 12*t*u.n+8*u.n*(u.d.profiles.I₂:ℂ)+1
    v = d/15+1/12 ∧ u.n^3*d/12 = 0 := by
  exact Bounded.half_two Bounded.width Bounded.tests
    ⟨h6, u.base_five PressurePlace.Quintic.five_identity⟩ f hr hp hn.1 hj hh hv

theorem half_quartics (h6 : u.lvl = 4) (hr : w.index u.k = 1/2) (hp : u.Signature 0 (1/12))
    (hn : u.NoEarly)
    (J : IntegerJet w 2 2) (hj : J.Ready u.Y) : u.present 4 2 ∧ ¬u.present 4 4 := by
  have hk : w.o u.k < 0 := f.fit.signed.hk
  obtain ⟨v,hv,_,he⟩ := w.matched_value hk (by decide : 4 ≤ 4)
    (by unfold TransportPairs.slot; decide : TransportPairs.slot 4 4)
    (d := 8) (by rw [hr]; norm_num) 0
  have hh : ¬u.present 4 4 := by
    intro h
    exact absurd (f.half_four_raw h6 hr hp hn J hj hv) (div_ne_zero
      (mul_ne_zero (mul_ne_zero (by norm_num) Complex.I_ne_zero)
        (mul_ne_zero Complex.I_ne_zero (mul_ne_zero (pow_ne_zero 0 u.nn) (he.mpr h)))) (by norm_num))
  obtain ⟨z,hz,_,he'⟩ := w.matched_value hk (by decide : 4 ≤ 4)
    (by unfold TransportPairs.slot; decide : TransportPairs.slot 4 2)
    (d := 4) (by rw [hr]; norm_num) 3
  obtain ⟨h₁,h₂⟩ := f.half_two_raw h6 hr hp hn J hj hh hz
  have hd := (mul_eq_zero.mp ((div_eq_zero_iff.mp h₂).resolve_right (by norm_num))).resolve_left
    (pow_ne_zero 3 u.nn)
  exact ⟨he'.mp (by rw [h₁,hd]; norm_num),hh⟩

/-- X152 I §4, h³ combination 2 C₅₂ − 3i C₅₃. -/
theorem three_quarters_raw (h6 : u.lvl = 4) (hr : w.index u.k = 3/4) (hp : u.Signature (-1/4) (1/16))
    (hm : m = 1/72) (hn : ¬u.present 1 1 ∧ ¬u.present 2 2)
    (J : IntegerJet w 2 2) (hj : J.Ready u.Y) : 5*u.n^3/96 = 0 := by
  -- C₅₂ + 6 C₅₄ cancels (4,4) before projecting to h³.
  exact Bounded.three_quarters Bounded.width Bounded.tests
    ⟨h6, u.base_five PressurePlace.Quintic.five_identity⟩ f hr hp hm hn.1 hj

/-- X152 I §4, h³ pivots at unit speed force U=0. -/
theorem full_four_raw (h6 : u.lvl = 4) (hr : w.index u.k = 1) (hp : u.Signature (-1/2) (1/6)) (hz : t = 0)
    (hn : ¬u.present 1 1 ∧ ¬u.present 3 3)
    (J : IntegerJet w 2 2) (hj : J.Ready u.Y) (h₂ : J.Good (u.cosMode 2 2/u.K)) {v : ℂ}
    (hv : AtValue w (u.cosMode 4 4/u.k^4) (Complex.I*(u.n^3*v))) : v = 0 := by
  exact Bounded.full_four Bounded.width Bounded.tests
    ⟨h6, u.base_five PressurePlace.Quintic.five_identity⟩ f hr hp hn.1 hj hv

theorem full_quartic (h6 : u.lvl = 4) (hr : w.index u.k = 1) (hp : u.Signature (-1/2) (1/6)) (hz : t = 0)
    (hn : ¬u.present 1 1 ∧ ¬u.present 3 3)
    (J : IntegerJet w 2 2) (hj : J.Ready u.Y) (h₂ : J.Good (u.cosMode 2 2/u.K)) : ¬u.present 4 4 := by
  have hk : w.o u.k < 0 := f.fit.signed.hk
  obtain ⟨v,hv,_,he⟩ := w.matched_value hk (by decide : 4 ≤ 4)
    (by unfold TransportPairs.slot; decide : TransportPairs.slot 4 4)
    (d := 4) (by rw [hr]; norm_num) 3
  exact fun h => he.mpr h (f.full_four_raw h6 hr hp hz hn J hj h₂ hv)

theorem classify (h6 : u.lvl = 4) (hN : testN = true) (hR : Reverse.test = true) (hF : Full.testN = true) :
    (u.Half ∧ w.index u.k = 1/2) ∨ (u.Matched ∧ w.index u.k = 1) := by
  obtain ⟨J⟩ := IntegerJet.exists_of (show w.o u.k < 0 from f.fit.signed.hk)
    (by decide : 0 < 2) (by decide : 2 ≤ 2 ∧ 2 ≤ 3)
  obtain ⟨_,ha,hr⟩ := f.speeds hN hR
  rcases hr with hr|hr|⟨hr,hm⟩
  · have hp := f.half_profile hr ha
    have hn := f.half_absent hr ha
    have hj := (Calm.data f ha (by linarith)).precision hn.1 hr.ge
    exact Or.inl ⟨⟨hp,hn,f.half_quartics h6 hr hp hn J (hj.ready J)⟩,hr⟩
  · have hp := f.full_profile hr ha
    have hz := (show Signed w 1 from f.fit.signed).full_zero hr f.spin_value
    have hh := Full.of_stationary f hr hp
    have hn := And.intro hh.first_missing (hh.third_missing hF)
    have hj := (Calm.data f ha hr.le).precision hn.1 (by linarith)
    have he := f.pair.hb
    rw [mul_one] at he
    exact Or.inr ⟨⟨hp,hn.1,hn.2,f.full_quartic h6 hr hp hz hn J (hj.ready J) (hj.wave J he)⟩,hr⟩
  have hc := Calm.data f ha (by linarith)
  have hn := hc.first_missing hr
  have hh := f.three_quarters_raw h6 hr (f.three_quarters_profile hr ha) hm
    ⟨hn,hc.second_gone (by linarith)⟩ J ((hc.precision hn (by linarith)).ready J)
  exact absurd hh (div_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 3 u.nn)) (by norm_num))

end Rates.Stationary

theorem EndPlace.stationary_parameters (v : EndPlace u) (h6 : u.lvl = 4)
    (hD : Envelope.stable 23 Level.d tailD = true) (hN : testN = true) (hR : Reverse.test = true) (hF : Full.testN = true)
    (hk : v.o u.k < 0) (ht : u.T ∈ v.reg) :
    v.small (u.x-c (-Complex.I*u.n)) ∧
    ((u.Half ∧ v.index u.k = 1/2) ∨ (u.Matched ∧ v.index u.k = 1)) := by
  obtain ⟨s,h⟩ := v.sign_exists hk
  obtain ⟨t,a,b,l,m,f⟩ := stationary h (v.Y_mem hk ht) hD
  obtain ⟨rfl,_⟩ := f.speeds hN hR
  exact ⟨h.growing,f.classify h6 hN hR hF⟩

end QS.ClockCurve.Curve
