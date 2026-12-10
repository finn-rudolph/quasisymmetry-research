module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- `swarm/M176/K4_sheet.md` §2.6 [1acb4528], `swarm/X83/wall.md`.
At δ h_F ≠ 0 a D-regular place with moving centre cannot lie on the square-root wall. -/
def RegularWallMoving : Prop :=
  ∀ k : Constants ℂ, k.dl * k.hF ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I → Moving k I →
      ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
        [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F']
        (δ : Derivation ℂ F' F'), IsInduced k I δ →
        ∀ ν : AddValuation F' (WithTop ℤ), IsPlace ν →
          let val : ChartRing → WithTop ℤ := fun f => ν (toExt I F' f)
          0 < val (coord .t) → IsDRegular ν δ → ResidueIndep ν ![toExt I F' (xMean k)] →
          val (coord .t) + 2 • val (spin k) = 0 → False

end QS
