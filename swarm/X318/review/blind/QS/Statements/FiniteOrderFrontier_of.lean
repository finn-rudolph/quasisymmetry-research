module

public import QS.Statements.FiniteOrderCommonLine
public import QS.Statements.IsodynamicZeroPairingJoin
public import QS.Statements.IsodynamicNonzeroPairingJoin
public import QS.Statements.FiniteOrderFrontier

@[expose] public section

namespace QS

def FiniteOrderFrontier_of : Prop :=
  FiniteOrderCommonLine ∧ IsodynamicZeroPairingJoin ∧ IsodynamicNonzeroPairingJoin →
    FiniteOrderFrontier

end QS
