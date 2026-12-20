module

public import QS.Statements.FiniteOrderCommonLine
public import QS.Statements.IsodynamicZeroPairingJoin
public import QS.Statements.IsodynamicNonzeroPairingJoin
public import QS.Statements.FiniteOrderFrontier

@[expose] public section

namespace QS

/-- M280 B4.4 §4 with M287 review Important 2 [f78b2eda].
The common line and the two isodynamic joins imply finite-order continuation. -/
def FiniteOrderFrontier_of : Prop :=
  FiniteOrderCommonLine ∧ IsodynamicZeroPairingJoin ∧ IsodynamicNonzeroPairingJoin →
    FiniteOrderFrontier

end QS
