module

public import QS.Defs.Places
public import Mathlib.RingTheory.LaurentSeries
public import Mathlib.RingTheory.HahnSeries.Valuation

@[expose] public section

namespace QS

open TStar

/-- Witness for Lemma L, `lean/statements/PlaceLeaf.md`, Witnesses.
The order valuation and d/dτ on ℂ((τ)) satisfy transversality at shift −1 with parameter τ. -/
def PlaceLeaf_witness : Prop :=
  let F := LaurentSeries ℂ
  let ν := HahnSeries.addVal ℤ ℂ
  (∀ c : ℂ, c ≠ 0 → ν (algebraMap ℂ F c) = 0) ∧
    ν (HahnSeries.single 1 1) = 1 ∧
    ∃ δ : Derivation ℂ F F, (∀ f : F, δ f = LaurentSeries.derivative ℂ f) ∧
      IsTransversal ν δ (-1)

end QS
