module

public import FifthAssembly
public import FifthFilters1
public import FifthFilters2

/-! The remaining obligation is a lower calculation with u=1, v=X.
No expansion, grade, support, weighted arithmetic or degree-five shape
appears in LowerForms. -/

@[expose] public section

namespace QS.Fifth

open Pressure Quartic Arithmetic Sparse

noncomputable section

def LowerForms : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → d.RegularOn J →
    d.CompatibleOn J → P5 d J → ∀ a A ω l₀ U V : ℝ, d.HasConicOn J a A ω l₀ →
      d.HasLowerWaveOn J a A ω U V → ∃ x : ℕ → ℝ,
      let y := extend d.profiles A ω U V x
      (a = 1 → Speed1.forms.Correct y d J ω (shape d 4)) ∧
      (a = 2 → Speed2.forms.Correct y d J ω (shape d 4))

theorem of_forms (check : LowerForms) : ConicFifthSlots := by
  apply of_lower
  intro d J hne hj hr hco hp a A ω l₀ U V hc hw
  obtain ⟨x,hf,hh⟩ := check d J hne hj hr hco hp a A ω l₀ U V hc hw
  let y := extend d.profiles A ω U V x
  have hA : A ≠ 0 := (zero_lt_one.trans hc.2.1).ne'
  have hω : ω ≠ 0 := hc.2.2.1
  have h01 : y 0 * y 1 = 1 := mul_inv_cancel₀ hA
  have h23 : y 2 * y 3 = 1 := mul_inv_cancel₀ hω
  have ho := orbit hr hc
  rcases hc.1 with h | h <;> subst a
  · have hs := (Speed1.projected y).slots h01 h23
    refine ⟨Speed1.forms.forces y, (hf rfl).rep Speed1.graded hr ho rfl, fun _ => ?_,
      fun h => by norm_num at h⟩
    exact ⟨Speed1.H.conclude d.profiles A ω U V x _ hA hω hs,
           Speed1.L.conclude d.profiles A ω U V x _ hA hω hs⟩
  · have hs := (Speed2.projected y).slots h01 h23
    refine ⟨Speed2.forms.forces y, (hh rfl).rep Speed2.graded hr ho rfl,
      fun h => by norm_num at h,fun _ => ?_⟩
    exact Speed2.B.conclude d.profiles A ω U V x _ hA hω hs

end

end QS.Fifth

#print axioms QS.Fifth.of_forms
