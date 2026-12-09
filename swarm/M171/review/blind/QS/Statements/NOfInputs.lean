module

public import QS.Statements.N
public import QS.Statements.TStar4
public import QS.Statements.Level2
public import QS.Statements.Bridge
public import QS.Statements.QZero

@[expose] public section

namespace QS

def NOfInputs : Prop := Level2 → Bridge → QZero → TStar4 → N

end QS
