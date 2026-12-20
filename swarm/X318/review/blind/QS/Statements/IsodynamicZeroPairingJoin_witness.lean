module

public import QS.Defs.IsodynamicJoin

@[expose] public section

namespace QS

def IsodynamicZeroPairingJoin_witness : Prop :=
  ∃ d : IsoJoin, d.Vacuum 0 ∧ IsBandInterval d.I d.I ∧ d.t₀ ∈ d.I

end QS
