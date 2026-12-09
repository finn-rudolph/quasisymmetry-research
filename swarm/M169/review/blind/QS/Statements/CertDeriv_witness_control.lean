module

public import QS.Defs.CertTable
public import QS.Data.CertWitness
public import QS.Data.TStar4

@[expose] public section

namespace QS

open Cert

def CertDeriv_witness_control : Prop :=
  checkDeriv Witness.d30_B 1 Witness.d30_comps Witness.d30_P Witness.d30_Qc = false

end QS
