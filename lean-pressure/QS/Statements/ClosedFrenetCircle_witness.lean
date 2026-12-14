module

public import QS.Defs.Frenet
public import QS.Defs.Rotation

@[expose] public section

namespace QS

/-- The radius-two tests of `statements/ClosedFrenetCircle.md`.
One and two traversals in arclength, and a clockwise primitive orbit in angle. -/
def ClosedFrenetCircle_witness : Prop :=
  let γ : ℝ → E3 := fun s => !₂[2 * Real.cos (s / 2), 2 * Real.sin (s / 2), 0]
  let η : ℝ → E3 := fun v => !₂[2 * Real.cos v, -2 * Real.sin v, 0]
  let K : E3 → E3 := fun x => !₂[x 1, -x 0, 0]
  HasConstantFrenetData γ (4 * Real.pi) (1 / 2) 0 ∧
  Set.InjOn γ (Set.Ico 0 (4 * Real.pi)) ∧
  HasConstantFrenetData γ (8 * Real.pi) (1 / 2) 0 ∧
  ¬ Set.InjOn γ (Set.Ico 0 (8 * Real.pi)) ∧
  IsAxisCircle (Set.range γ) 0 !₂[0, 0, 1] 2 ∧
  IsConstantSpeedOrbit (Set.range γ) K η 2

end QS
