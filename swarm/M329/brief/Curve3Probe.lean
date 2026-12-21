module

public import QS.Lib.ClockCurveExclusionCurve
import QS.Lib.ActiveClockFieldRates
import QS.Lib.ActiveClockFieldPilot

/-! M329 brief probe (not for the tree): a curve at P5 beside `Curve`, with the link to the input kept.
It checks that 24 at r = 3 supplies every field, and that the base API of `Curve` typechecks at r = 3. -/

@[expose] public section

namespace QS.ClockCurve

open LaurentSeries TaylorField Pressure ActiveClock

noncomputable section

structure Curve3 where
  d : PressureData
  J : Set ℝ
  s : ℝ
  hr : d.RegularOn J
  hc : d.CompatibleOn J
  hs : s ∈ J
  rows : TaylorRowsThrough d s 3
  active : d.ActiveThroughAt s 3
  moving : derivative ℂ (taylorAt d.k s) ≠ 0
  finite : d.FiniteClockStateAt s 3

/-- The link to the input: the structure carries exactly `d, J, s`. -/
theorem reduce3 (h24 : QS.ActiveClockField) {d : PressureData} {J : Set ℝ} {s : ℝ}
    (hr : d.RegularOn J) (hc : d.CompatibleOn J) (hs : s ∈ J)
    (h : TaylorRowsThrough d s 3) (ha : d.ActiveThroughAt s 3)
    (hk : IsAlgebraic (d.clockField s) (taylorAt d.k s)) :
    ∃ u : Curve3, u.d = d ∧ u.J = J ∧ u.s = s := by
  obtain ⟨⟨a, ha₀, ha₁⟩, _, _, _, _, _, hf⟩ := h24 d J hr hc s hs 3 (by decide) (by decide) h ha
  exact ⟨⟨d, J, s, hr, hc, hs, h, ha, fun he => ha₁ (flat_iff_D_zero.mpr he a ha₀), hf hk⟩,
    rfl, rfl, rfl⟩

/-- The old curve forgets to the new one only with activity through three:
`Curve.active` is activity through four, and a quartic-only curve has no active pair through three. -/
def Curve.toCurve3 (u : Curve) (ha : u.d.ActiveThroughAt u.s 3) : Curve3 where
  d := u.d
  J := u.J
  s := u.s
  hr := u.hr
  hc := u.hc
  hs := u.hs
  rows := ⟨u.rows.1, fun m hm hm' => u.rows.2 m hm (hm'.trans (by decide))⟩
  active := ha
  moving := u.moving
  finite := by
    refine ⟨u.finite.1, fun a => ?_⟩
    obtain ⟨h1, h2, h3, h4, h5, h6, h7⟩ := u.finite.2 a
    exact ⟨h1, h2, h3, h4, h5, h6, fun j m hj hm => h7 j m (hj.trans (by decide)) hm⟩

/-- A structure weaker than both: rows and finite state through three, activity through four. -/
structure CurveCore where
  d : PressureData
  J : Set ℝ
  s : ℝ
  hr : d.RegularOn J
  hc : d.CompatibleOn J
  hs : s ∈ J
  rows : TaylorRowsThrough d s 3
  active : d.ActiveThroughAt s 4
  moving : derivative ℂ (taylorAt d.k s) ≠ 0
  finite : d.FiniteClockStateAt s 3

def Curve3.toCore (u : Curve3) : CurveCore :=
  ⟨u.d, u.J, u.s, u.hr, u.hc, u.hs, u.rows,
    by obtain ⟨j, m, hj, hm, ha⟩ := u.active; exact ⟨j, m, hj.trans (by decide), hm, ha⟩,
    u.moving, u.finite⟩

def Curve.toCore (u : Curve) : CurveCore :=
  ⟨u.d, u.J, u.s, u.hr, u.hc, u.hs, ⟨u.rows.1, fun m hm hm' => u.rows.2 m hm (hm'.trans (by decide))⟩,
    u.active, u.moving,
    ⟨u.finite.1, fun a => by
      obtain ⟨h1, h2, h3, h4, h5, h6, h7⟩ := u.finite.2 a
      exact ⟨h1, h2, h3, h4, h5, h6, fun j m hj hm => h7 j m (hj.trans (by decide)) hm⟩⟩⟩

/-- The pilot from activity through four and rows through three, as the 17 `u.active` users need it. -/
example (u : CurveCore) : PilotEquations u.d u.s :=
  pilot_equations u.hr u.hs (pilot_of_active u.hc u.hs le_rfl u.active) (by decide) u.rows

namespace Curve3

variable (u : Curve3)

def k := taylorAt u.d.k u.s
def n : ℂ := u.d.profiles.n
def x := taylorAt u.d.x u.s
def Y := taylorAt u.d.Yc u.s
def K := u.k ^ 2

theorem Dx : derivative ℂ u.x =
    u.x ^ 2 + c u.n ^ 2 * (1 - u.K⁻¹ ^ 2) + 2 * c u.n * u.Y / u.K := by
  rw [inv_pow, K, ← pow_mul]
  exact D_x u.hr u.hs u.rows

/-- The pilot and the late recovery at r = 3, as the old callers use them at r = 4. -/
example : PilotEquations u.d u.s :=
  pilot_equations u.hr u.hs (pilot_of_active u.hc u.hs (by decide) u.active) (by decide) u.rows

end Curve3

end

end QS.ClockCurve
