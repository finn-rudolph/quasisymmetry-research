module

public import QS.Statements.TConstCurv
public import QS.Statements.ConstCurvAlgebraic
public import QS.Statements.ConstCurvNoPole

@[expose] public section

namespace QS

/-- `swarm/X73/constant_curvature.md` (the proof of its Theorem: constant `x` gives a Killing
germ; otherwise the orbit is algebraic, its function field has a place over `x = ∞`, and that
place is impossible), in chart form; `statements/N_proof_nodes.md` §5, (P5).
The two leaves of 90f798f4 give (P5), `QS.TConstCurv`. -/
def TConstCurvOfLeaves : Prop :=
  ConstCurvAlgebraic → ConstCurvNoPole → TConstCurv

end QS
