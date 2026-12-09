module

public import QS.Defs.Places
public import Mathlib.RingTheory.MvPolynomial.WeightedHomogeneous
public import Mathlib.Algebra.MvPolynomial.Derivation

@[expose] public section

namespace QS

open TStar

/-- Clause G of the place lemma (graph fact b3997828; `swarm/M152/lemma.md` §3), without the
rows; English text `lean/statements/PlaceLemma.md`, Statement 3b.
At a place `ν` with uniformizer `z`, shift `s` and graded derivation `(dbar, φ)`: for
coordinates `y i` with `ν (y i) ≥ -w i` and leading coefficients `η i = res (z ^ (w i) y i)`
that satisfy `D (y i) = Φ i (y)` with `Φ i` over a subring `K₀` of constants on which `ν` is
`0`, of weight at most `w i + σ`, the top parts `Φ i` of weight `w i + σ` satisfy at `η`:
`top i (η) = 0` if `s > -σ`; `top i (η) = dbar (η i) - w i φ η i` if `s = -σ`;
`dbar (η i) = w i φ η i` if `s < -σ`. And for a polynomial relation `G (y) = 0` of weight at
most `N`, every iterate of the top derivation on the part of weight `N` of `G` vanishes at
`η`. -/
def PlaceLeading : Prop :=
  ∀ (k : Constants ℂ) (I : Ideal ChartRing), I.IsPrime → IsDStable k I →
    ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
      [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F']
      (δ : Derivation ℂ F' F'), IsInduced k I δ →
      ∀ ν : AddValuation F' (WithTop ℤ), IsPlace ν → ∀ s : ℤ, HasShift ν δ s →
      ∀ z : F', ν z = 1 →
      ∀ (dbar : Derivation ℤ (ResField ν) (ResField ν)) (φ : ResField ν),
        IsGraded ν δ s z dbar φ →
      ∀ (r : ℕ) (y : Fin r → F') (w : Fin r → ℤ) (lead : Fin r → valRing ν),
        (∀ i, (lead i : F') = z ^ (w i) * y i) →
      ∀ K₀ : Subring F', (∀ a ∈ K₀, a ≠ 0 → ν a = 0) → (∀ a ∈ K₀, δ a = 0) →
      ∀ ρ : K₀ →+* ResField ν,
        (∀ (a : K₀) (h : valRing ν), (h : F') = (a : F') → ρ a = resMap ν h) →
      ∀ (Φ : Fin r → MvPolynomial (Fin r) K₀) (σ : ℤ),
        (∀ i, δ (y i) = MvPolynomial.eval₂ K₀.subtype y (Φ i)) →
        (∀ (i : Fin r) (m : ℤ), w i + σ < m →
          MvPolynomial.weightedHomogeneousComponent w m (Φ i) = 0) →
        let η : Fin r → ResField ν := fun i => resMap ν (lead i)
        let top : Fin r → MvPolynomial (Fin r) K₀ := fun i =>
          MvPolynomial.weightedHomogeneousComponent w (w i + σ) (Φ i)
        (∀ i : Fin r,
          (-σ < s → MvPolynomial.eval₂ ρ η (top i) = 0) ∧
          (s = -σ → MvPolynomial.eval₂ ρ η (top i) = dbar (η i) - w i • (φ * η i)) ∧
          (s < -σ → dbar (η i) = w i • (φ * η i))) ∧
        ∀ G : MvPolynomial (Fin r) K₀, MvPolynomial.eval₂ K₀.subtype y G = 0 →
          ∀ N : ℤ, (∀ m : ℤ, N < m → MvPolynomial.weightedHomogeneousComponent w m G = 0) →
          ∀ j : ℕ, MvPolynomial.eval₂ ρ η
            ((⇑(MvPolynomial.mkDerivation K₀ top))^[j]
              (MvPolynomial.weightedHomogeneousComponent w N G)) = 0

end QS
