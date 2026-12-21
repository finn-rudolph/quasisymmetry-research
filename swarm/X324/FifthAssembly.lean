module

public import FifthCombined
public import FifthBank1
public import FifthBank2

/-! No packed integer or clearing factor occurs in the remaining equations.
The premises identify the selected lower residuals with *unscaled* signed
products of named lower entries. The arithmetic of every product, slot and
final weighted sum is checked separately. -/

@[expose] public section

namespace QS.Fifth

open Pressure Arithmetic

noncomputable section

def ProductCheck : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → ∀ hr : d.RegularOn J,
    d.CompatibleOn J → P5 d J → ∀ a A ω l₀ U V : ℝ, ∀ hc : d.HasConicOn J a A ω l₀,
      d.HasLowerWaveOn J a A ω U V → ∃ t : Lower d J ω (shape d 4), ∃ x : ℕ → ℝ,
      let f := t.forces (clock hr hc)
      let y := extend d.profiles A ω U V x
      (a = 1 → Speed1.Sums f y) ∧ (a = 2 → Speed2.Sums f y)

theorem of_products (check : ProductCheck) : ConicFifthSlots := by
  apply of_selected
  intro d J hne hj hr hco hp a A ω l₀ U V hc hw
  obtain ⟨t,x,hf,hh⟩ := check d J hne hj hr hco hp a A ω l₀ U V hc hw
  let y := extend d.profiles A ω U V x
  have h01 : y 0 * y 1 = 1 := mul_inv_cancel₀ (zero_lt_one.trans hc.2.1).ne'
  have h23 : y 2 * y 3 = 1 := mul_inv_cancel₀ hc.2.2.1
  exact ⟨t,x,fun ha => (hf ha).slots h01 h23,fun ha => (hh ha).slots h01 h23⟩

end

end QS.Fifth

#print axioms QS.Fifth.of_products
