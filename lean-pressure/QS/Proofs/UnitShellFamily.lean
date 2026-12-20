module

public import QS.Proofs.UnitShellChart
public import QS.Proofs.UnitShellEquilibrium

/-! Lane M314. The joint (Boozer) family of a `UnitShell`, translated by the rotation. -/

@[expose] public section

namespace QS.UnitShell

open FillingExample RotationExample
open scoped ContDiff

variable {S : UnitShell}

/-- Boozer angles on every level, smooth in the flux, with the rotation as translation of the
second angle. -/
theorem Valid.family (hS : S.Valid) : ∃ X : ℝ → ℝ × ℝ → E3,
    IsJointFamily S.V S.B S.Ψ S.J X ∧
      ∀ t ∈ S.J, HasAngularOrbit (rotatePoint 0 north) (rotationField 0 north) (X t) 1 0 1 :=
  sorry

end QS.UnitShell
