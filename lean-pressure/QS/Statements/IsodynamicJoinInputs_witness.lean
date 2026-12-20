module

public import QS.Defs.IsodynamicReference

@[expose] public section

namespace QS

/-- A4 witness, statements/IsodynamicJoinInputs.md.
A vacuum with unit joining strength and flux value zero works at either pairing. -/
def IsodynamicJoinInputs_witness : Prop :=
  ∀ m : ℝ, m = 0 ∨ m = 1 → ∃ d : IsoJoin, d.Vacuum m ∧ d.Center 0

end QS
