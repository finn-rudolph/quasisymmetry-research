module

public import QS.Data.CertDetC6

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertDetSound` (`lean/statements/CertElimDet.md`): N = 0 C6, the 3 × 3 matrix of M165 `n0.tex`
l. 258 with determinant -90720, passes. -/
def CertDet_witness_accept : Prop :=
  detCheck Data.C6.c6 = true

end QS
