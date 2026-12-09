module

public import QS.Defs.Places
public import Mathlib.RingTheory.PowerSeries.Derivative

@[expose] public section

namespace QS

open TStar

/-- Clause F of the place lemma (graph fact b3997828; `swarm/M152/lemma.md` §6), without the
rows, on the valuation ring in place of its completion; English text
`lean/statements/PlaceLemma.md`, Statement 7.
At a `D`-regular place `ν` the Taylor flow `f ↦ ∑ v^j / j! · D^j f` is an injective ring
homomorphism from the valuation ring to the power series over it, and it carries `D` to the
derivative in `v`. -/
def PlaceTaylor : Prop :=
  ∀ (k : Constants ℂ) (I : Ideal ChartRing), I.IsPrime → IsDStable k I →
    ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
      [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F']
      (δ : Derivation ℂ F' F'), IsInduced k I δ →
      ∀ ν : AddValuation F' (WithTop ℤ), IsPlace ν → IsDRegular ν δ →
        ∃ T : valRing ν →+* PowerSeries (valRing ν), Function.Injective T ∧
          (∀ (f : valRing ν) (j : ℕ),
            (j.factorial : F') * ((PowerSeries.coeff j (T f) : valRing ν) : F') =
              (⇑δ)^[j] (f : F')) ∧
          ∀ f g : valRing ν, (g : F') = δ (f : F') →
            T g = PowerSeries.derivative (R := valRing ν) (T f)

end QS
