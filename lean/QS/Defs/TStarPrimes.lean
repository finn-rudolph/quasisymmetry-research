module

public import QS.Defs.TStarSystem
public import Mathlib.RingTheory.AlgebraicIndependent.Basic
public import Mathlib.RingTheory.Localization.FractionRing

/-! The language of prime ideals of the chart ring in which the parts of (T*) are stated
(`statements/N_proof_nodes.md` §5, Invariant subvarieties; `lean/statements/TCore.md`, Objects in
the statement). An irreducible closed subset `S` of the chart corresponds to its prime ideal
`I = I(S)`. The definitions are made for every ideal; the statements apply them to primes. -/

@[expose] public section

namespace QS.TStar

/-- `I` is `D`-stable at the constants `k`: `D` maps `I` into itself. For `I = I(S)`: `S` is
`D`-invariant. -/
def IsDStable (k : Constants ℂ) (I : Ideal ChartRing) : Prop :=
  ∀ f ∈ I, D k f ∈ I

/-- `I` is moving at the constants `k`: one of the seven components `D t, ..., D η` is not in
`I`. For a `D`-stable prime `I = I(S)`: the derivation that `D` induces on the function field
of `S` is not zero (`D ≠ 0` on `S`). -/
def Moving (k : Constants ℂ) (I : Ideal ChartRing) : Prop :=
  ∃ i : Coord, D k (coord i) ∉ I

/-- `f` is constant modulo `I`: it differs from a complex number by an element of `I`. For
`I = I(S)`: the function `f` is constant on `S`. -/
def ConstMod (I : Ideal ChartRing) (f : ChartRing) : Prop :=
  ∃ c : ℂ, f - algebraMap ℂ ChartRing c ∈ I

/-- The transcendence degree over `ℂ` of the ring of fractions of the chart ring modulo `I`.
For a prime `I = I(S)` this ring is the function field of `S`, and the value is the dimension
of `S`. -/
noncomputable def trdegMod (I : Ideal ChartRing) : Cardinal :=
  Algebra.trdeg ℂ (FractionRing (ChartRing ⧸ I))

end QS.TStar
