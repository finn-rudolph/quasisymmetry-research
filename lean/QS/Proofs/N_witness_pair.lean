module

public import QS.Statements.N_witness_pair
import QS.Proofs.NCircle
import Mathlib.Tactic.NormNum

public section

namespace QS

open CircleExample

theorem N_witness_pair.proof : N_witness_pair :=
  ⟨circle, domain, magnetic 0, generator 0, ⟨conditions 0 0 (by norm_num), vacuum, commute 0⟩⟩

end QS
