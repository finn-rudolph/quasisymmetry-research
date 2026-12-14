module

import QS.Statements.PressureRows
import QS.Statements.QuarticRigidity
import QS.Statements.ActiveClockField
import QS.Statements.ClockCurveExclusion
import QS.Statements.CubicFirstExclusion
import QS.Lib.TaylorFieldClock

/-! Input checks for 24–26. Paper statements are explicit premises. -/

namespace QS

open Pressure TaylorField Filter Topology

-- M207's complex clock with κ = 1/g, even when s ≠ 0.
example (d : PressureData) (s : ℝ) :
    d.clockAt s = taylorLaurent
      (fun l : ℝ => Complex.exp (Complex.I * (d.profiles.g⁻¹ : ℝ) * l)) s := rfl

-- The real Taylor construction of 20 uses the same coefficient embedding.
private theorem realTaylor (f : ℝ → ℝ) (s : ℝ) :
    taylorAt f s = realToLaurent (taylorSeries f s) := rfl

private theorem zeroSeries {J : Set ℝ} {s : ℝ} (ho : IsOpen J) (hs : s ∈ J)
    {f : ℝ → ℝ} (h : ∀ l ∈ J, f l = 0) : taylorAt f s = 0 := by
  have he : f =ᶠ[𝓝 s] fun _ => 0 := eventually_of_mem (ho.mem_nhds hs) fun l hl => h l hl
  rw [realTaylor, taylorSeries_congr he, taylorSeries_zero, map_zero]

-- Check each cutoff separately against 19, with no extra rows.
private theorem atP4 {d : PressureData} {J : Set ℝ} {s : ℝ} (ho : IsOpen J) (hs : s ∈ J)
    (h : P4 d J) : TaylorRowsThrough d s 2 := by
  refine ⟨zeroSeries ho hs (fun l hl => sub_eq_zero.mpr (h.1 l hl)), ?_⟩
  intro m hlo hhi
  rcases (show m = 2 ∨ m = 3 by omega) with rfl | rfl
  · exact ⟨zeroSeries ho hs fun l hl => (h.2 l hl).1, fun i hi hi' => by omega⟩
  · refine ⟨zeroSeries ho hs fun l hl => (h.2 l hl).2.2, ?_⟩
    intro i hi hi'
    obtain rfl : i = 2 := by omega
    exact zeroSeries ho hs fun l hl => (h.2 l hl).2.1

private theorem atP5 {d : PressureData} {J : Set ℝ} {s : ℝ} (ho : IsOpen J) (hs : s ∈ J)
    (h : P5 d J) : TaylorRowsThrough d s 3 := by
  have prev := atP4 ho hs h.1
  refine ⟨prev.1, ?_⟩
  intro m hlo hhi
  by_cases hm : m ≤ 3
  · exact prev.2 m hlo hm
  obtain rfl : m = 4 := by omega
  refine ⟨zeroSeries ho hs fun l hl => (h.2 l hl).2.2, ?_⟩
  intro i hi hi'
  rcases (show i = 2 ∨ i = 3 by omega) with rfl | rfl
  · exact zeroSeries ho hs fun l hl => (h.2 l hl).1
  · exact zeroSeries ho hs fun l hl => (h.2 l hl).2.1

private theorem atP6 {d : PressureData} {J : Set ℝ} {s : ℝ} (ho : IsOpen J) (hs : s ∈ J)
    (h : P6 d J) : TaylorRowsThrough d s 4 := by
  have prev := atP5 ho hs h.1
  refine ⟨prev.1, ?_⟩
  intro m hlo hhi
  by_cases hm : m ≤ 4
  · exact prev.2 m hlo hm
  obtain rfl : m = 5 := by omega
  refine ⟨zeroSeries ho hs fun l hl => (h.2 l hl).2.2.2, ?_⟩
  intro i hi hi'
  rcases (show i = 2 ∨ i = 3 ∨ i = 4 by omega) with rfl | rfl | rfl
  · exact zeroSeries ho hs fun l hl => (h.2 l hl).1
  · exact zeroSeries ho hs fun l hl => (h.2 l hl).2.1
  · exact zeroSeries ho hs fun l hl => (h.2 l hl).2.2.1

-- The apparently more general selection in 19 really fixes the transform
-- jets and permits only integral powers of the clock for an active pair.
example (d : PressureData) (J : Set ℝ) (hc : d.CompatibleOn J)
    (s : ℝ) (hs : s ∈ J) (j m : ℕ) (hj : j ≤ 4) (hm : TransportPairs.slot j m)
    (ha : d.modes.ActiveAt s j m) :
    d.profiles.j₂ = 0 ∧ d.profiles.j₄ = 0 ∧
      ∃ (p : ℤ) (h : ℕ), IsReducedSpeed (d.profiles.g * d.profiles.n) p h ∧ h ∣ m := by
  have present : ¬d.modes.AbsentOn J j m := by
    intro h
    obtain ⟨a, b⟩ := h s hs
    simp [TransportPairs.ActiveAt, a, b] at ha
  obtain ⟨_, _, all | ⟨j₂, j₄, p, h, hw, slots⟩⟩ := hc
  · exact (present (all j m hj hm)).elim
  · exact ⟨j₂, j₄, p, h, hw, Classical.byContradiction fun hn => present (slots j m hj hm hn)⟩

-- The common field in 24 can be used at P5 before the last four rows of 25.
example (s24 : ActiveClockField) (d : PressureData) (J : Set ℝ) (hr : d.RegularOn J)
    (hc : d.CompatibleOn J) (h5 : P5 d J) (s : ℝ) (hs : s ∈ J)
    (act : d.modes.ActiveAt s 2 2) (alg : IsAlgebraic (d.clockField s) (taylorAt d.k s)) :
    d.FiniteClockStateAt s 3 :=
  (s24 d J hr hc s hs 3 (by decide) (by decide) (atP5 hr.isOpen hs h5)
    ⟨2, 2, by decide, by unfold TransportPairs.slot; decide, act⟩).2.2.2.2.2.2 alg

-- The 19 output supplies the center and rows for the dependent case of 29.
example (s25 : ClockCurveExclusion) (d : BoozerDisk) (c : TransportPairs)
    (h : d.HasPressureRows c) (s : ℝ) (act : (d.rowData c).ActiveThroughAt s 2) :
    Transcendental ((d.rowData c).clockField s) (taylorAt (Frenet.curvature d.axis) s) := by
  obtain ⟨hr, hc, _, _, _, _, _, h6⟩ := h
  obtain ⟨j, m, hj, hm, ha⟩ := act
  exact s25 _ _ hr hc s (Set.mem_univ s) (atP6 hr.isOpen (Set.mem_univ s) h6)
    ⟨j, m, hj.trans (by decide), hm, ha⟩

-- The other case of 29 can go straight from 26 to 23.
example (s26 : CubicFirstExclusion) (s23 : QuarticRigidity)
    (d : PressureData) (J : Set ℝ) (hn : J.Nonempty) (hi : IsPreconnected J)
    (hr : d.RegularOn J) (hc : d.CompatibleOn J) (hp : d.ParticularThrough J 2)
    (h6 : P6 d J) : d.ConstantOn J :=
  (s23 d J hn hi hr (s26 d J hn hi hr hc hp h6) h6).1

end QS
