module

public import QS.Defs.Places
public import Mathlib.RingTheory.LaurentSeries

@[expose] public section

namespace QS

open TStar

/-- Clause C of the place lemma (graph fact b3997828; `swarm/M152/lemma.md` §4, first
sentence), without the rows; English text `lean/statements/PlaceLemma.md`, Statement 4.
For a moving `D`-stable prime `I` of transcendence degree 1, a finite extension `F'` of its
function field with the induced derivation, a place `ν` of `F'` and a uniformizer `p`: `F'`
embeds in the Laurent series `ℂ((X))` with `p ↦ X`, the order of a series being the valuation,
with dense image, and the derivation becomes `V d/dX` with `V` the series of `D p`; and the
place is transversal. -/
def PlaceCurve : Prop :=
  ∀ (k : Constants ℂ) (I : Ideal ChartRing), I.IsPrime → IsDStable k I → Moving k I →
    trdegMod I = 1 →
    ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
      [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F']
      (δ : Derivation ℂ F' F'), IsInduced k I δ →
      ∀ ν : AddValuation F' (WithTop ℤ), IsPlace ν → ∀ p : F', ν p = 1 →
        (∃ φ : F' →+* LaurentSeries ℂ, Function.Injective φ ∧
          (∀ c : ℂ, φ (algebraMap ℂ F' c) = HahnSeries.C c) ∧
          φ p = HahnSeries.single 1 1 ∧
          (∀ f : F', (φ f).orderTop = ν f) ∧
          (∀ (g : LaurentSeries ℂ) (n : ℤ), ∃ f : F', (n : WithTop ℤ) ≤ (g - φ f).orderTop) ∧
          ∀ f : F', φ (δ f) = φ (δ p) * LaurentSeries.derivative ℂ (φ f)) ∧
        ∃ s : ℤ, IsTransversal ν δ s

end QS
