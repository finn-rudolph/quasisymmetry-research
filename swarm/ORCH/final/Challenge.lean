module

public import QS.Statements.N

/-! The comparator's challenge (swarm/ORCH/final_tree.sh puts it at QS/Challenge.lean): the frozen statement `QS.N`
restated as the theorem to be proved, with `sorry` as the placeholder of its proof. The comparator takes from it only
the statement and the definitions it uses; it rejects a solution whose proof depends on `sorryAx`. -/

public theorem QS.N.proof : QS.N := sorry
