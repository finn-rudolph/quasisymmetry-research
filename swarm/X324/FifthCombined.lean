module

public import FifthTransfer
public import FifthSumH
public import FifthSumL
public import FifthSumB

/-! Reduction to concrete, *unweighted* coefficients of the four lower residuals.
Their table entries are the only remaining assumptions. In particular no premise
mentions a level-five shape, any of the three conclusions, or a weighted test. -/

@[expose] public section

namespace QS.Fifth

open Pressure Arithmetic

noncomputable section

/-- All unknowns are lower shapes, lower scalar sources and the remaining
coordinates of the evaluation point. Coordinates 0 through 21 are fixed. -/
def SelectedSlots : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → ∀ hr : d.RegularOn J,
    d.CompatibleOn J → P5 d J → ∀ a A ω l₀ U V : ℝ, ∀ hc : d.HasConicOn J a A ω l₀,
      d.HasLowerWaveOn J a A ω U V → ∃ t : Lower d J ω (shape d 4), ∃ x : ℕ → ℝ,
      let f := t.forces (clock hr hc)
      let y := extend d.profiles A ω U V x
      (a = 1 → Speed1.Slots f y) ∧ (a = 2 → Speed2.Slots f y)

theorem of_selected (check : SelectedSlots) : ConicFifthSlots := by
  apply of_tables
  intro d J hne hj hr hco hp a A ω l₀ U V hc hw
  obtain ⟨t,x,hf,hh⟩ := check d J hne hj hr hco hp a A ω l₀ U V hc hw
  let f := t.forces (clock hr hc)
  have hA : A ≠ 0 := (zero_lt_one.trans hc.2.1).ne'
  have hω : ω ≠ 0 := hc.2.2.1
  refine ⟨t, fun ha => ?_, fun ha => ?_⟩
  · exact ⟨Speed1.H.conclude d.profiles A ω U V x f hA hω (hf ha),
           Speed1.L.conclude d.profiles A ω U V x f hA hω (hf ha)⟩
  · exact Speed2.B.conclude d.profiles A ω U V x f hA hω (hh ha)

end

end QS.Fifth

#print axioms QS.Fifth.of_selected
