module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- `swarm/M176/K4_sheet.md` §2.5 [a5f03b8f], `swarm/X78/regular_center.md`.
At a D-regular place over t = 0, bounded c and d force the residue of x to be complex. -/
def RegularBoundedCentre : Prop :=
  ∀ k : Constants ℂ, k.dl ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I → Moving k I →
      ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
        [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F']
        (δ : Derivation ℂ F' F'), IsInduced k I δ →
        ∀ ν : AddValuation F' (WithTop ℤ), IsPlace ν →
          let val : ChartRing → WithTop ℤ := fun f => ν (toExt I F' f)
          0 < val (coord .t) → IsDRegular ν δ →
          0 ≤ val (coord .c) → 0 ≤ val (coord .d) →
            ∃ b : ℂ, 0 < val (xMean k - algebraMap ℂ ChartRing b)

end QS
