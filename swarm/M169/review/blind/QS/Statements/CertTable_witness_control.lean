module

public import QS.Defs.CertTable
public import QS.Data.CertWitness
public import QS.Data.TStar4

@[expose] public section

namespace QS

open Cert

def CertTable_witness_control : Prop :=
  checkTable x91Alph Witness.d30_B 1 TStar.Data.R0_Xi Witness.r0_control = false

end QS
