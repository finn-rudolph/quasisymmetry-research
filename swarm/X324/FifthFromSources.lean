module

public import FifthBase
public import FifthBuild1
public import FifthBuild2

/-! No shape data are assumed in SourceCheck. All supplied polynomials
are scalar parts from PressureSources in the original coordinates. -/

@[expose] public section

namespace QS.Fifth

open Pressure Quartic Arithmetic

noncomputable section

def SourceCheck : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → d.RegularOn J →
    d.CompatibleOn J → P5 d J → ∀ a A ω l₀ U V : ℝ, d.HasConicOn J a A ω l₀ →
      d.HasLowerWaveOn J a A ω U V → ∃ x : ℕ → ℝ,
      let y := extend d.profiles A ω U V x
      x 7 = d.profiles.j₄ ∧
      (a = 1 → Speed1.Sources d J ω y) ∧ (a = 2 → Speed2.Sources d J ω y)

theorem of_sources (check : SourceCheck) : ConicFifthSlots := by
  apply of_base
  intro d J hne hj hr hco hp a A ω l₀ U V hc hw
  obtain ⟨x,hx,hf,hh⟩ := check d J hne hj hr hco hp a A ω l₀ U V hc hw
  refine ⟨x,hx, fun ha => Speed1.build (frame_extend hr hc hx ?_) (hf ha),
                fun ha => Speed2.build (frame_extend hr hc hx ?_) (hh ha)⟩
  · simpa only [Nat.cast_one] using ha
  · simpa only [Nat.cast_ofNat] using ha

end

end QS.Fifth

#print axioms QS.Fifth.of_sources
