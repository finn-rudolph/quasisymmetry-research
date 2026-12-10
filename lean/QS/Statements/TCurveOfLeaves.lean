module

public import QS.Statements.TCurve
public import QS.Statements.CurvePoleCells
public import QS.Statements.CurveNoPoleI
public import QS.Statements.CurveNoPoleII
public import QS.Statements.CurveNoPoleIII

@[expose] public section

namespace QS

/-- `swarm/X75/result.md`, second paragraph ("a nonconstant `k` on the compact normalization of
an algebraic orbit must have a pole", the classification of the poles, the three exclusions), in
chart form at `δ h_F ≠ 0`; `statements/N_proof_nodes.md` §5, (P4).
The pole cells of 58f63063 and the three alternatives of c398917b give (P4), `QS.TCurve`. -/
def TCurveOfLeaves : Prop :=
  CurvePoleCells → CurveNoPoleI → CurveNoPoleII → CurveNoPoleIII → TCurve

end QS
