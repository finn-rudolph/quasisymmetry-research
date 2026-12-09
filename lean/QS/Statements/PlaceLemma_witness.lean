module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- Witness for the place lemma (`lean/statements/PlaceLemma.md`, Witnesses).
At some complex constants with `δ h_F ≠ 0` the zero ideal of the chart ring is prime, `D`-stable
and moving, its function field carries the induced derivation, which is not zero, and has a place
at which `t` has positive valuation and the derivation has some shift. So the hypotheses of
`PlaceShift`, `PlaceGraded`, `PlaceRamified` (with `F' = F`, `e = 1`), `PlaceStatic` and
`PlaceLeading` can be met, and those of `PlaceCurve` except the transcendence degree. -/
def PlaceLemma_witness : Prop :=
  ∃ k : Constants ℂ, k.dl * k.hF ≠ 0 ∧
    (⊥ : Ideal ChartRing).IsPrime ∧ IsDStable k ⊥ ∧ Moving k ⊥ ∧
    ∃ δ : Derivation ℂ (FunctionField ⊥) (FunctionField ⊥), IsInduced k ⊥ δ ∧
      (∃ f : FunctionField ⊥, δ f ≠ 0) ∧
      ∃ ν : AddValuation (FunctionField ⊥) (WithTop ℤ), IsPlace ν ∧
        0 < ν (toFF ⊥ (coord .t)) ∧ ∃ s : ℤ, HasShift ν δ s

end QS
