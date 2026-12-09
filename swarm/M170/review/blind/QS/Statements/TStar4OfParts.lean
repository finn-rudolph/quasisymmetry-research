module

public import QS.Statements.TStar4
public import QS.Statements.TCore
public import QS.Statements.TCurve
public import QS.Statements.TConstCurv

@[expose] public section

namespace QS

def TStar4OfParts : Prop :=
  TCore → TCurve → TConstCurv → TStar4

end QS
