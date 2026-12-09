module

public import QS.Statements.TStar4
public import QS.Statements.TCore
public import QS.Statements.TCurve
public import QS.Statements.TConstCurv

@[expose] public section

namespace QS

/-- `statements/N_proof_nodes.md` §5, "(T*) is the conjunction of (P1)-(P5)", in four-row ideal
form; its proof is M163's Lemma 1(a), (b) (`swarm/M163/lane/result.md` §3.3) and the case of
transcendence degree 0.
The three parts (T), (P4) and (P5) give (T*_4). -/
def TStar4OfParts : Prop :=
  TCore → TCurve → TConstCurv → TStar4

end QS
