module

public import QS.Defs.IsodynamicJoin

@[expose] public section

namespace QS

/-- B4.4b witness, statements/IsodynamicZeroPairingJoin.md.
Pairing can vanish throughout a vacuum collar with a unit-strength join. -/
def IsodynamicZeroPairingJoin_witness : Prop :=
  ∃ d : IsoJoin, d.Vacuum 0 ∧ IsBandInterval d.I d.I ∧ d.t₀ ∈ d.I

end QS
