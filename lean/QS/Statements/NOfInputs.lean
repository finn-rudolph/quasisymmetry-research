module

public import QS.Statements.N
public import QS.Statements.TStar4
public import QS.Statements.Level2
public import QS.Statements.Bridge
public import QS.Statements.QZero

@[expose] public section

namespace QS

/-- The composition: `swarm/M156/composition.tex` §§2-7, with Steps 1-2 of Prop. `prop:const` replaced by (T*_4)
along the frame quotient (`rounds/R19/formalization_plan/plan.md`, "Where (T*_4) enters").
(N) follows from level 2, the bridge, the statement on arcs without quadrupole, and (T*_4). -/
def NOfInputs : Prop := Level2 → Bridge → QZero → TStar4 → N

end QS
