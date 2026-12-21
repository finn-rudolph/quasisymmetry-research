module

public import QS.Lib.ClockCurveExclusionCurve
import QS.Lib.ActiveClockFieldRates

/-! M329 referee probe (not for the tree): NL2b §3.2's level-indexed curve, its `reduce_at` with the four
equalities, the old signature as a corollary, and the old `Curve` as the case lvl = 4. A copy in its own
namespace, so that the original `Curve` stays untouched. -/

@[expose] public section

namespace QS.ClockCurveProbe

open LaurentSeries TaylorField Pressure ActiveClock

noncomputable section

structure Curve where
  d : PressureData
  J : Set ℝ
  s : ℝ
  hr : d.RegularOn J
  hc : d.CompatibleOn J
  hs : s ∈ J
  lvl : ℕ
  three_le : 3 ≤ lvl
  le_four : lvl ≤ 4
  rows : TaylorRowsThrough d s lvl
  active : d.ActiveThroughAt s lvl
  moving : derivative ℂ (taylorAt d.k s) ≠ 0
  finite : d.FiniteClockStateAt s lvl

theorem Curve.two_le (u : Curve) : 2 ≤ u.lvl := le_trans (by decide) u.three_le
theorem Curve.four_le (u : Curve) : 4 ≤ u.lvl + 1 := by have := u.three_le; omega
theorem Curve.rows_six (u : Curve) (h6 : u.lvl = 4) : TaylorRowsThrough u.d u.s 4 := h6 ▸ u.rows
theorem Curve.lvl_cases (u : Curve) : u.lvl = 3 ∨ u.lvl = 4 := by
  have := u.three_le; have := u.le_four; omega

theorem reduce_at (h24 : QS.ActiveClockField) {d : PressureData} {J : Set ℝ} {s : ℝ} {r : ℕ}
    (h3 : 3 ≤ r) (h4 : r ≤ 4) (hr : d.RegularOn J) (hc : d.CompatibleOn J) (hs : s ∈ J)
    (h : TaylorRowsThrough d s r) (ha : d.ActiveThroughAt s r)
    (hk : IsAlgebraic (d.clockField s) (taylorAt d.k s)) :
    ∃ u : Curve, u.d = d ∧ u.J = J ∧ u.s = s ∧ u.lvl = r := by
  obtain ⟨⟨a, ha₀, ha₁⟩, _, _, _, _, _, hf⟩ := h24 d J hr hc s hs r (by omega) h4 h ha
  exact ⟨⟨d, J, s, hr, hc, hs, r, h3, h4, h, ha,
    fun he => ha₁ (flat_iff_D_zero.mpr he a ha₀), hf hk⟩, rfl, rfl, rfl, rfl⟩

/-- The old signature, as a corollary. -/
theorem reduce (h24 : QS.ActiveClockField) {d : PressureData} {J : Set ℝ} {s : ℝ}
    (hr : d.RegularOn J) (hc : d.CompatibleOn J) (hs : s ∈ J)
    (h : TaylorRowsThrough d s 4) (ha : d.ActiveThroughAt s 4)
    (hk : IsAlgebraic (d.clockField s) (taylorAt d.k s)) : Nonempty Curve :=
  (reduce_at h24 (by decide) le_rfl hr hc hs h ha hk).elim fun u _ => ⟨u⟩

/-- The old curve is the case lvl = 4, field by field. -/
def ofOld (u : QS.ClockCurve.Curve) : Curve :=
  ⟨u.d, u.J, u.s, u.hr, u.hc, u.hs, 4, by decide, le_rfl, u.rows, u.active, u.moving, u.finite⟩

theorem ofOld_lvl (u : QS.ClockCurve.Curve) : (ofOld u).lvl = 4 := rfl

/-- 25E's use: after `reduce_at` at r = 3 with `rfl` patterns, the curve's series are the input's. -/
example (h24 : QS.ActiveClockField) {d : PressureData} {J : Set ℝ} {s : ℝ}
    (hr : d.RegularOn J) (hc : d.CompatibleOn J) (hs : s ∈ J)
    (h : TaylorRowsThrough d s 3) (ha : d.ActiveThroughAt s 3)
    (hk : IsAlgebraic (d.clockField s) (taylorAt d.k s))
    (H : ∀ u : Curve, u.lvl = 3 → taylorAt u.d.pD u.s = 0) : taylorAt d.pD s = 0 := by
  obtain ⟨u, rfl, rfl, rfl, h3⟩ := reduce_at h24 (by decide) (by decide) hr hc hs h ha hk
  exact H u h3

end

end QS.ClockCurveProbe
