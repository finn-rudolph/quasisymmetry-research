module

public import QS.Defs.CertTable
public import QS.Data.CertWitness
public import QS.Data.TStar4

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertTableSound`: the table check accepts X91's frozen row R0 with X91's alphabet,
at the bias (tcd)^16, against its copy. -/
def CertTable_witness_accept : Prop :=
  checkTable x91Alph Witness.d30_B 1 TStar.Data.R0_Xi Witness.r0 = true

end QS
