module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- `swarm/M176/K4_sheet.md` §2.9 [0e11e0c0] (i), `swarm/X84/slope_projection.md` lines 9–53.
At a generic (t,x)-place, Dx cannot have a pole of order at least that of ℓ. -/
def NoLogPoleTX : Prop :=
  ∀ k : Constants ℂ, k.dl ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I → Moving k I →
      trdegMod I = 2 →
      ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
        [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F']
        (δ : Derivation ℂ F' F'), IsInduced k I δ →
        ∀ ν : AddValuation F' (WithTop ℤ), IsPlace ν →
          let val : ChartRing → WithTop ℤ := fun f => ν (toExt I F' f)
          0 < val (coord .t) → ResidueIndep ν ![toExt I F' (xMean k)] →
          val (D k (xMean k)) < 0 → val (D k (xMean k)) ≤ val (ell k) → False

end QS
