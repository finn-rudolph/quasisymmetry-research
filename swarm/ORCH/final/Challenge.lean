module

public import QS.Statements.N

/-! The comparator's challenge (swarm/ORCH/final_tree.sh): the frozen statement `QS.N` restated as the theorem to be
proved. The `sorry` is its placeholder: this file lives only in the challenge project, whose export is passed to
`lake comparator --challenge-from-export`; the tree the comparator judges has no `sorry` (the user, 11 Dec 2026). -/

public theorem QS.N.proof : QS.N := sorry
