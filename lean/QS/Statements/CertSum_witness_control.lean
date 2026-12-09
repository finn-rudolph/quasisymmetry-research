module

public import QS.Defs.CertTable
public import QS.Data.CertWitness
public import QS.Data.TStar4

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertSumSound`: the sum check rejects A1L2 with one coefficient changed. -/
def CertSum_witness_control : Prop :=
  checkSum Witness.a1l2_control = false

end QS
