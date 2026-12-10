module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- Witness for the place lemma (`lean/statements/PlaceLemma.md`, Witnesses): a transversal
place exists.
At some complex constants with `δ h_F ≠ 0` the function field of the zero ideal of the chart
ring, with the induced derivation, has a place that is transversal of some order (expected: the
order of vanishing along `a = 0`, transversal of order `0`). So the left side of Lemma 0 (c) in
`PlaceGraded` and the hypothesis "transversal" of `PlaceRamified` can hold. -/
def PlaceLemma_witness_transversal : Prop :=
  ∃ k : Constants ℂ, k.dl * k.hF ≠ 0 ∧
    (⊥ : Ideal ChartRing).IsPrime ∧ IsDStable k ⊥ ∧
    ∃ δ : Derivation ℂ (FunctionField ⊥) (FunctionField ⊥), IsInduced k ⊥ δ ∧
      ∃ ν : AddValuation (FunctionField ⊥) (WithTop ℤ), IsPlace ν ∧
        ∃ s : ℤ, IsTransversal ν δ s

end QS
