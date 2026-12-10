module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- Clause E of the place lemma (graph fact b3997828; `swarm/M152/lemma.md` §1), without the
rows; English text `lean/statements/PlaceLemma.md`, Statement 2.
For a `D`-stable prime `I` of the chart ring, a place `ν` of its function field and a place `ν'`
of a finite extension that lies over `ν` with ramification index `e`: a shift at least `s` at
`ν` gives a shift at least `e s` at `ν'`, an exact shift `s` gives the exact shift `e s`, a
transversal place of order `s + 1` gives one of order `e s + 1`, and a `D`-regular place gives
a `D`-regular place. -/
def PlaceRamified : Prop :=
  ∀ (k : Constants ℂ) (I : Ideal ChartRing), I.IsPrime → IsDStable k I →
    ∀ δ₀ : Derivation ℂ (FunctionField I) (FunctionField I), IsInduced k I δ₀ →
    ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
      [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F']
      (δ : Derivation ℂ F' F'), IsInduced k I δ →
      ∀ ν : AddValuation (FunctionField I) (WithTop ℤ), IsPlace ν →
      ∀ ν' : AddValuation F' (WithTop ℤ), IsPlace ν' →
      ∀ e : ℕ, LiesOver ν' ν e →
        (∀ s : ℤ, (HasShift ν δ₀ s → HasShift ν' δ ((e : ℤ) * s)) ∧
          (IsExactShift ν δ₀ s → IsExactShift ν' δ ((e : ℤ) * s)) ∧
          (IsTransversal ν δ₀ s → IsTransversal ν' δ ((e : ℤ) * s))) ∧
        (IsDRegular ν δ₀ → IsDRegular ν' δ)

end QS
