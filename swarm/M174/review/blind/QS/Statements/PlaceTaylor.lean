module

public import QS.Defs.Places
public import Mathlib.RingTheory.PowerSeries.Derivative

@[expose] public section

namespace QS

open TStar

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
