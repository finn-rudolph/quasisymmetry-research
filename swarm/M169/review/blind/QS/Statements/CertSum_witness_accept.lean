module

public import QS.Defs.CertTable
public import QS.Data.CertWitness
public import QS.Data.TStar4

@[expose] public section

namespace QS

open Cert

def CertSum_witness_accept : Prop :=
  checkSum Witness.a1l2 = true

end QS
