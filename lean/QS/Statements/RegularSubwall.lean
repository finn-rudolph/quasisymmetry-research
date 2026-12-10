module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- `swarm/M176/K4_sheet.md` §2.5 [e7997b82], `swarm/M154/subwall.md`, with REVIEW §2 item 1.
A D-regular place with moving centre cannot have a spin pole strictly below the square-root
wall. The eight-row stratum ideal uses M163 Theorem A. -/
def RegularSubwall : Prop :=
  ∀ k : Constants ℂ, k.dl ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I → Moving k I →
      ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
        [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F']
        (δ : Derivation ℂ F' F'), IsInduced k I δ →
        ∀ ν : AddValuation F' (WithTop ℤ), IsPlace ν →
          let val : ChartRing → WithTop ℤ := fun f => ν (toExt I F' f)
          0 < val (coord .t) → IsDRegular ν δ → ResidueIndep ν ![toExt I F' (xMean k)] →
          val (spin k) < 0 → 0 < val (coord .t * spin k ^ 2) → False

end QS
