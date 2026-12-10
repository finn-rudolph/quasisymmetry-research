module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- `swarm/M176/K4_sheet.md` §2.4 [0d12eb98], `swarm/X78/logarithmic_unbounded.md` lines 7–37.
At a D-regular place over t = 0, x and tz are bounded. A transcendental residue of x
bounds the spin pole order by half the order of t. -/
def RegularSlope : Prop :=
  ∀ k : Constants ℂ, k.dl ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I → Moving k I →
      ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
        [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F']
        (δ : Derivation ℂ F' F'), IsInduced k I δ →
        ∀ ν : AddValuation F' (WithTop ℤ), IsPlace ν →
          let val : ChartRing → WithTop ℤ := fun f => ν (toExt I F' f)
          0 < val (coord .t) → IsDRegular ν δ →
          0 ≤ val (xMean k) ∧ 0 ≤ val (coord .t * spin k) ∧
            (ResidueIndep ν ![toExt I F' (xMean k)] → 0 ≤ val (coord .t) + 2 • val (spin k))

end QS
