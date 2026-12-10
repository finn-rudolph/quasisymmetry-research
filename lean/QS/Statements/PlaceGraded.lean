module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- Lemma 0 (a), (b), (c), (e) of the place lemma (graph fact b3997828; `swarm/M152/lemma.md`
§0), without the rows; English text `lean/statements/PlaceLemma.md`, Statement 1b.
For a `D`-stable prime `I` of the chart ring, a finite extension `F'` of its function field with
the induced derivation, a place `ν` of `F'`, an integer `s` and a uniformizer `z`:
(a), (b) if the derivation has shift at least `s` at `ν`, the residue derivation and the
multiplier exist: the graded derivation at `(ν, s, z)`;
(c) `ν` is transversal of order `s + 1` if and only if the shift is at least `s`, the residue
derivation is `0` and the multiplier is not;
(e) if the derivation is `z ^ s D'` with `D'` mapping the valuation ring and its maximal ideal
into themselves and not the ring into the ideal, then the shift is at least `s` and the residue
derivation is the map induced by `D'`, and is not `0`. -/
def PlaceGraded : Prop :=
  ∀ (k : Constants ℂ) (I : Ideal ChartRing), I.IsPrime → IsDStable k I →
    ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
      [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F']
      (δ : Derivation ℂ F' F'), IsInduced k I δ →
      ∀ ν : AddValuation F' (WithTop ℤ), IsPlace ν → ∀ (s : ℤ) (z : F'), ν z = 1 →
        (HasShift ν δ s →
          ∃ (dbar : Derivation ℤ (ResField ν) (ResField ν)) (φ : ResField ν),
            IsGraded ν δ s z dbar φ) ∧
        (IsTransversal ν δ s ↔ HasShift ν δ s ∧
          ∃ (dbar : Derivation ℤ (ResField ν) (ResField ν)) (φ : ResField ν),
            IsGraded ν δ s z dbar φ ∧ dbar = 0 ∧ φ ≠ 0) ∧
        ∀ D' : F' → F', (∀ f : F', δ f = z ^ s * D' f) → IsDRegular ν D' →
          (∃ g : F', 0 ≤ ν g ∧ ν (D' g) = 0) →
          HasShift ν δ s ∧
          ∀ (dbar : Derivation ℤ (ResField ν) (ResField ν)) (φ : ResField ν),
            IsGraded ν δ s z dbar φ →
            dbar ≠ 0 ∧ ∀ g h : valRing ν, (h : F') = D' g → dbar (resMap ν g) = resMap ν h

end QS
