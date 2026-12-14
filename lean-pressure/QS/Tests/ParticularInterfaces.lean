module

import QS.Statements.PressureRows
import QS.Statements.ParticularAlgebraicity
import QS.Statements.ParticularPlaces
import QS.Statements.ParticularConics
import QS.Statements.QuarticRigidity
import QS.Statements.ClosedFrenetCircle

/-! Interface checks only. The mathematical statements are explicit arguments. -/

namespace QS

open scoped WithZero

-- Verify all eight coordinate choices after passing to the generated field.
example (d : PressureData) (s : ℝ) :
    (d.coord s 0 : LaurentSeries ℂ) = Pressure.taylorAt d.k s ∧
    (d.coord s 1 : LaurentSeries ℂ) = Pressure.taylorAt d.σ s ∧
    (d.coord s 2 : LaurentSeries ℂ) = Pressure.taylorAt d.pD s ∧
    (d.coord s 3 : LaurentSeries ℂ) = Pressure.taylorAt d.Yc s ∧
    (d.coord s 4 : LaurentSeries ℂ) = Pressure.taylorAt (deriv d.pD) s ∧
    (d.coord s 5 : LaurentSeries ℂ) = Pressure.taylorAt (deriv d.Yc) s ∧
    (d.coord s 6 : LaurentSeries ℂ) = Pressure.taylorAt (deriv (deriv d.pD)) s ∧
    (d.coord s 7 : LaurentSeries ℂ) = Pressure.taylorAt (deriv (deriv d.Yc)) s :=
  ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

-- The residual used by 20 has the opposite sign to the new contribution in 19.
private theorem residual (s19 : PressureRows) (d : PressureData) (J : Set ℝ)
    (hr : d.RegularOn J) (h5 : Pressure.P5 d J) (l : ℝ) (hl : l ∈ J) :
    Pressure.C (d.without 3) 4 3 l = (d.modes.a 3 1 l - 3 * d.modes.a 3 3 l) / 5 := by
  have eq : Pressure.C d 4 3 l - Pressure.C (d.without 3) 4 3 l =
      (3 * d.modes.a 3 3 l - d.modes.a 3 1 l) / 5 := ((s19.2 d J hr).cubic l hl).2.2
  rw [(h5.2 l hl).2.1, zero_sub, neg_eq_iff_eq_neg, neg_div', neg_sub] at eq
  exact eq

-- Cubic application in 26, once the two oscillators have been written on a common lattice.
example (s19 : PressureRows) (s20 : ParticularAlgebraicity) (d : PressureData) (J : Set ℝ)
    (hc : IsPreconnected J) (hr : d.RegularOn J) (hm : d.MovesOn J)
    (hp : d.ParticularThrough J 2) (h6 : Pressure.P6 d J)
    (ht : Pressure.IsTrigOn (fun l => (d.modes.a 3 1 l - 3 * d.modes.a 3 3 l) / 5) J) :
    ∃ U ⊆ J, U.Nonempty ∧ d.AnalyticOn U ∧ ∀ s ∈ U,
      IsAlgebraic (IntermediateField.adjoin ℂ {Pressure.taylorAt d.k s})
        (Pressure.taylorAt d.pD s) := by
  obtain ⟨ω, M, c, A, B, hn, h⟩ := ht
  obtain ⟨U, hu, ne, _, _, _, _, ha, alg⟩ :=
    (s20 d J hc hr hm hp h6.1.1
      ⟨ω, M, c, A, B, hn, fun l hl => (residual s19 d J hr h6.1 l hl).trans (h l hl)⟩).2
  exact ⟨U, hu, ne, ha, fun s hs => alg s hs 2⟩

-- Analytic step of 22. P5 supplies the zero-residual case and the same center works for 21.
example (s19 : PressureRows) (s20 : ParticularAlgebraicity) (s21 : ParticularPlaces)
    (d : PressureData) (J : Set ℝ) (hc : IsPreconnected J) (hr : d.RegularOn J)
    (hm : d.MovesOn J) (hp : d.ParticularThrough J 3) (h5 : Pressure.P5 d J)
    (ha : d.AnalyticOn J) (s : ℝ) (hs : s ∈ J)
    (v : Valuation (d.germField s) ℤᵐ⁰) (hv : PressurePlace.IsPlace v)
    (hk : 1 < v (d.coord s 0)) : v (d.coord s 3) ≤ 1 := by
  have ht : Pressure.IsTrigOn (Pressure.C (d.without 3) 4 3) J := by
    refine ⟨1, 0, 0, 0, 0, one_ne_zero, fun l hl => ?_⟩
    rw [residual s19 d J hr h5 l hl, (hp 3 1 le_rfl (by unfold TransportPairs.slot; decide) l hl).1,
      (hp 3 3 le_rfl (by unfold TransportPairs.slot; decide) l hl).1]
    simp
  have hp₂ : d.ParticularThrough J 2 := fun j m hj => hp j m (hj.trans (by decide))
  have alg := (s20 d J hc hr hm hp₂ h5.1 ht).1 ha s hs
  exact ((s21 d J hc hr hm hp h5 ha s hs alg v hv).2.2 hk).2.2.2.1

-- A moving P6 input to 23 retains all of P5 with the same geometric parameters.
example (s22 : ParticularConics) (d : PressureData) (J : Set ℝ)
    (hc : IsPreconnected J) (hr : d.RegularOn J) (hm : d.MovesOn J)
    (hp : d.ParticularThrough J 3) (h6 : Pressure.P6 d J) :
    ∃ a A ω l₀ : ℝ, d.HasConicOn J a A ω l₀ :=
  s22 d J hc hr hm hp h6.1

-- Particular branch of 29 and the normalized closure step of 30 on the actual disk of 19.
example (s23 : QuarticRigidity) (s08 : ClosedFrenetCircle)
    (U : Set E3) (B : E3 → E3) (p : E3 → ℝ) (d : BoozerDisk) (c : TransportPairs)
    (hd : IsBoozerDisk U B p d) (h19 : d.HasPressureRows c)
    (hp : (d.rowData c).ParticularThrough Set.univ 3) :
    c.AbsentOn Set.univ 4 2 ∧ c.AbsentOn Set.univ 4 4 ∧
    ∃ k σ : ℝ, (∀ l, Frenet.curvature d.axis l = k ∧ Frenet.torsion d.axis l = 0 ∧
      d.tilt l = σ) ∧ ∃ o e, IsAxisCircle (Set.range d.axis) o e k⁻¹ := by
  obtain ⟨hr, _, _, _, _, _, _, h6⟩ := h19
  obtain ⟨⟨k, τ, σ, h⟩, hm, hn⟩ :=
    s23 _ _ Set.univ_nonempty isPreconnected_univ hr hp h6
  have hk : ∀ l, Frenet.curvature d.axis l = k := fun l => (h l (Set.mem_univ _)).1
  have ht : ∀ l, Frenet.torsion d.axis l = τ := fun l => (h l (Set.mem_univ _)).2.1
  obtain ⟨hz, ⟨o, e, circle, _⟩, _⟩ := s08.1 d.axis d.period k τ
    ⟨hd.closed_axis.period_pos, hd.closed_axis.periodic, hd.smooth_axis.of_le (by simp),
      hd.unit_speed, (hk 0) ▸ hd.curvature_pos 0, hk, ht⟩
  exact ⟨hm, hn, k, σ, fun l => ⟨hk l, (ht l).trans hz, (h l (Set.mem_univ _)).2.2⟩,
    o, e, circle⟩

end QS
