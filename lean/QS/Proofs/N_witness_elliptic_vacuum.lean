module

public import QS.Statements.N_witness_elliptic_vacuum
import QS.Proofs.NCircle
import Mathlib.Tactic.NormNum

public section

namespace QS

open CircleExample

theorem N_witness_elliptic_vacuum.proof : N_witness_elliptic_vacuum :=
  ⟨circle, domain, magnetic 0, generator 1, conditions 0 1 (by norm_num), vacuum,
    bracket_nonzero, 0, elliptic 0 1 (by norm_num)⟩

end QS
