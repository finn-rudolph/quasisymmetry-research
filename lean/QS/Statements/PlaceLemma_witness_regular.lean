module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- Witness for the place lemma (`lean/statements/PlaceLemma.md`, Witnesses): a `D`-regular
place exists.
At some complex constants (expected: `δ = 0`, where `a - a₀` with `a₀² = h_F` divides its
derivative) the function field of the zero ideal of the chart ring, with the induced derivation,
which is not zero, has a `D`-regular place and a nonzero element `τ` of positive valuation; the
place is tangent (Lemma 0 (e) with `D' = δ`, `s = 0`, added by M174's referee). So
the hypotheses of `PlaceRegular` can be met, and `D`-regular places as in `PlaceShift` and
`PlaceRamified` exist. -/
def PlaceLemma_witness_regular : Prop :=
  ∃ k : Constants ℂ,
    (⊥ : Ideal ChartRing).IsPrime ∧ IsDStable k ⊥ ∧
    ∃ δ : Derivation ℂ (FunctionField ⊥) (FunctionField ⊥), IsInduced k ⊥ δ ∧
      (∃ f : FunctionField ⊥, δ f ≠ 0) ∧
      ∃ ν : AddValuation (FunctionField ⊥) (WithTop ℤ), IsPlace ν ∧ IsDRegular ν δ ∧
        (∃ τ : FunctionField ⊥, 0 < ν τ ∧ ν τ ≠ ⊤) ∧ ∃ g : FunctionField ⊥, 0 ≤ ν g ∧ ν (δ g) = 0

end QS
