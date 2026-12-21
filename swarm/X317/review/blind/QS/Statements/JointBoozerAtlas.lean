module

public import QS.Defs.RegularBand

@[expose] public section

namespace QS

def JointBoozerAtlas : Prop :=
  ∀ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsRegularBand V B p s I → HasJointCharts V B s I →
      HasJointAtlas V B s I ∧ (HasAngularLeaves V B s I → HasFixedPhaseLine V B s I)

end QS
