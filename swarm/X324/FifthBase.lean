module

public import FifthFilled1
public import FifthFilled2

/-! Only 17 ordinary homogeneous expressions per speed remain as input.
They are the 12 parts of the degree-four displacement and 5 source parts. -/

@[expose] public section

namespace QS.Fifth

open Pressure Quartic Arithmetic QS.Fifth.Affine

noncomputable section

def BaseCheck : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → d.RegularOn J →
    d.CompatibleOn J → P5 d J → ∀ a A ω l₀ U V : ℝ, d.HasConicOn J a A ω l₀ →
      d.HasLowerWaveOn J a A ω U V → ∃ x : ℕ → ℝ,
      let y := extend d.profiles A ω U V x
      x 7 = d.profiles.j₄ ∧
      (a = 1 → Speed1.Base d J ω y) ∧ (a = 2 → Speed2.Base d J ω y)

theorem frame_extend {d : PressureData} {J : Set ℝ} {a A ω l₀ U V : ℝ} {i : ℕ}
    (hr : d.RegularOn J) (hc : d.HasConicOn J a A ω l₀)
    {x : ℕ → ℝ} (hj : x 7 = d.profiles.j₄) (ha : a = (i : ℝ)) :
    Frame d J i A ω (extend d.profiles A ω U V x) :=
  ⟨clock hr hc, by rw [hc.2.2.2.1, ha], mul_inv_cancel₀ (zero_lt_one.trans hc.2.1).ne',
    mul_inv_cancel₀ hc.2.2.1, rfl, rfl, rfl, rfl, hj⟩

theorem of_base (check : BaseCheck) : ConicFifthSlots := by
  apply of_entries
  intro d J hne hj hr hco hp a A ω l₀ U V hc hw
  obtain ⟨x,hx,hf,hh⟩ := check d J hne hj hr hco hp a A ω l₀ U V hc hw
  refine ⟨x, fun ha => Speed1.fill (frame_extend hr hc hx ?_) (hf ha),
             fun ha => Speed2.fill (frame_extend hr hc hx ?_) (hh ha)⟩
  · simpa only [Nat.cast_one] using ha
  · simpa only [Nat.cast_ofNat] using ha

end

end QS.Fifth

#print axioms QS.Fifth.of_base
