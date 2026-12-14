module

public import QS.Defs.RankOneRows

@[expose] public section

namespace QS

/-- [59416ee3, f5853066], X157/transverse steps 1–5 and REVIEW §§1–2.
Periodic real V data satisfying all six post-solve rows have constant
curvature and torsion, including the zero-state and flat cases. -/
def TransverseKernelRigidity : Prop :=
  ∀ (d : RankOne.Data) (L : ℝ), d.c.InV →
    d.RegularOn Set.univ → d.HasPeriod L → d.RiccatiOn Set.univ →
    d.TransverseRowsOn Set.univ → d.ConstantOn Set.univ

end QS
