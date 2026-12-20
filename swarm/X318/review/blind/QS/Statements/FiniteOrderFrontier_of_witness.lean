module

public import QS.Statements.FiniteOrderFrontier_of
public import QS.Statements.FiniteOrderCommonLine_witness

@[expose] public section

namespace QS

def FiniteOrderFrontier_of_witness : Prop :=
  (FiniteOrderCommonLine ∧ IsodynamicZeroPairingJoin ∧ IsodynamicNonzeroPairingJoin) ∧
    FiniteOrderCommonLine_witness

end QS
