module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- `swarm/M176/K4_sheet.md` §2.3 [b400eeac], Theorem B_N with the guard of REVIEW §2 item 3.
At a generic (t,x)-place, polar ℓ cannot have strictly smaller valuation than Dx. -/
def NoTransversalTX : Prop :=
  ∀ k : Constants ℂ, k.dl * k.hF ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I → Moving k I →
      trdegMod I = 2 →
      ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
        [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F']
        (δ : Derivation ℂ F' F'), IsInduced k I δ →
        ∀ ν : AddValuation F' (WithTop ℤ), IsPlace ν →
          let val : ChartRing → WithTop ℤ := fun f => ν (toExt I F' f)
          0 < val (coord .t) → ResidueIndep ν ![toExt I F' (xMean k)] →
          val (ell k) < 0 → val (ell k) < val (D k (xMean k)) → False

end QS
