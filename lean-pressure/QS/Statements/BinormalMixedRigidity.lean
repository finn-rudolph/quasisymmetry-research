module

public import QS.Defs.RankOneRows

@[expose] public section

namespace QS

/-- [59416ee3], X157/lproject, lsurface, lcurve and REVIEW §4.
In L with nonzero mixed cubic the indicated rows already force constant
curvature and torsion on an open interval, including H₀₄ = e²/8. -/
def BinormalMixedRigidity : Prop :=
  ∀ (d : RankOne.Data) (J : Set ℝ), J.Nonempty → IsPreconnected J →
    d.c.InL → d.c.e ≠ 0 → d.RegularOn J → d.RiccatiOn J →
    d.MixedRowsOn J → d.ConstantOn J

end QS
