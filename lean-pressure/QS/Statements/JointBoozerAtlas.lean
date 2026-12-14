module

public import QS.Defs.RegularBand

@[expose] public section

namespace QS

/-- [5a3f3149], X162/geometry §1, X145/surface §1 and Q5 §1.
Joint charts form a smooth local atlas with integral affine transitions.
On angular bands the primitive line is fixed in transported markings. -/
def JointBoozerAtlas : Prop :=
  ∀ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsRegularBand V B p s I → HasJointCharts V B s I →
      HasJointAtlas V B s I ∧ (HasAngularLeaves V B s I → HasFixedPhaseLine V B s I)

end QS
