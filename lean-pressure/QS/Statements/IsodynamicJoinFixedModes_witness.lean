module

public import QS.Defs.IsodynamicReference

@[expose] public section

namespace QS

/-- Proposition B witness, statements/IsodynamicJoinFixedModes.md.
The pairing-one vacuum has an adapted reference with constant profile one. -/
def IsodynamicJoinFixedModes_witness : Prop :=
  ∃ (d : IsoJoin) (U : Set E3), d.Vacuum 1 ∧ d.Center 0 ∧ d.Adapted (fun _ => 1) U

end QS
