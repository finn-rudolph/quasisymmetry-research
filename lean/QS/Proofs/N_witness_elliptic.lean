module

public import QS.Statements.N_witness_elliptic
import QS.Proofs.NCircle
import Mathlib.Tactic.NormNum

public section

namespace QS

open CircleExample

theorem N_witness_elliptic.proof : N_witness_elliptic :=
  ⟨circle, domain, magnetic 1, generator 0, conditions 1 0 (by norm_num), commute 1,
    curl_nonzero, 0, elliptic 1 0 (by norm_num)⟩

end QS
