module

public import QS.Statements.FiniteOrderFrontier_of
public import QS.Statements.FiniteOrderCommonLine_witness

@[expose] public section

namespace QS

/-- Assembly witness, statements/FiniteOrderFrontier_of.md.
The three premises together with the order-one frontier example of B4.4a. -/
def FiniteOrderFrontier_of_witness : Prop :=
  (FiniteOrderCommonLine ∧ IsodynamicZeroPairingJoin ∧ IsodynamicNonzeroPairingJoin) ∧
    FiniteOrderCommonLine_witness

end QS
