module

public import QS.Defs.Places
public import Mathlib.RingTheory.MvPolynomial.WeightedHomogeneous

@[expose] public section

namespace QS

open TStar

/-- Clause S of the place lemma (graph fact b3997828; `swarm/M152/lemma.md` §2), without the
rows; English text `lean/statements/PlaceLemma.md`, Statement 3.
At a place `ν` with uniformizer `z` of a finite extension `F'` of the function field of a
`D`-stable prime: for elements `y i` with `ν (y i) ≥ -w i`, representatives `η i` of their
coefficients at order `-w i`, a subring `K₀` on whose nonzero elements `ν` is `0`, and a
polynomial `P` over `K₀` with no part of weight above `N`: `z ^ N * P(y)` lies in the valuation
ring and is congruent to `P_N(η)`, the part of weight `N` at the leading coefficients, modulo
the maximal ideal. -/
def PlaceStatic : Prop :=
  ∀ (k : Constants ℂ) (I : Ideal ChartRing), I.IsPrime → IsDStable k I →
    ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
      [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F'],
      ∀ ν : AddValuation F' (WithTop ℤ), IsPlace ν → ∀ z : F', ν z = 1 →
      ∀ (r : ℕ) (y η : Fin r → F') (w : Fin r → ℤ),
        (∀ i, ((-(w i) : ℤ) : WithTop ℤ) ≤ ν (y i)) →
        (∀ i, 0 < ν (z ^ (w i) * y i - η i)) →
      ∀ K₀ : Subring F', (∀ a ∈ K₀, a ≠ 0 → ν a = 0) →
      ∀ (P : MvPolynomial (Fin r) K₀) (N : ℤ),
        (∀ m : ℤ, N < m → MvPolynomial.weightedHomogeneousComponent w m P = 0) →
        0 ≤ ν (z ^ N * MvPolynomial.eval₂ K₀.subtype y P) ∧
        0 < ν (z ^ N * MvPolynomial.eval₂ K₀.subtype y P -
          MvPolynomial.eval₂ K₀.subtype η (MvPolynomial.weightedHomogeneousComponent w N P))

end QS
