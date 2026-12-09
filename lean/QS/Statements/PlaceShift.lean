module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- Lemma 0 of the place lemma (graph fact b3997828; `swarm/M152/lemma.md` §0: the definition of
the shift, "every derivation has some shift", Lemma 0 (c), (d) and the sentence after its proof),
without the rows; English text `lean/statements/PlaceLemma.md`, Statement 1.
For a `D`-stable prime `I` of the chart ring, a finite extension `F'` of its function field with
the induced derivation, and a place `ν` of `F'`: the derivation has some shift at `ν`; if it is
not zero it has an exact shift `s`, and there the place is transversal of order `s + 1` or some
unit `g` has `ν (D g) = s`; and `ν` is `D`-regular exactly when the shift is at least `0`. -/
def PlaceShift : Prop :=
  ∀ (k : Constants ℂ) (I : Ideal ChartRing), I.IsPrime → IsDStable k I →
    ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
      [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F']
      (δ : Derivation ℂ F' F'), IsInduced k I δ →
      ∀ ν : AddValuation F' (WithTop ℤ), IsPlace ν →
        (∃ s : ℤ, HasShift ν δ s) ∧
        ((∃ f : F', δ f ≠ 0) → ∃ s : ℤ, IsExactShift ν δ s ∧
          (IsTransversal ν δ s ∨ ∃ g : F', ν g = 0 ∧ ν (δ g) = (s : WithTop ℤ))) ∧
        (IsDRegular ν δ ↔ HasShift ν δ 0)

end QS
