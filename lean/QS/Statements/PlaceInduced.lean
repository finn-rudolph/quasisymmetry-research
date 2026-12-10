module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- The setting of the place lemma (graph fact b3997828; `swarm/M152/lemma.md` §0: "then `D`
extends uniquely to `F'`, characteristic 0"), without the rows; English text
`lean/statements/PlaceLemma.md`, Statement 0.
For a `D`-stable prime `I` of the chart ring and a finite extension `F'` of its function field,
there is exactly one `ℂ`-derivation of `F'` that induces `D` on the image of the chart ring. -/
def PlaceInduced : Prop :=
  ∀ (k : Constants ℂ) (I : Ideal ChartRing), I.IsPrime → IsDStable k I →
    ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
      [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F'],
      ∃! δ : Derivation ℂ F' F', IsInduced k I δ

end QS
