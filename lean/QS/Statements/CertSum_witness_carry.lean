module

public import QS.Defs.CertTable
public import QS.Data.CertWitness
public import QS.Data.TStar4

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertSumSound`: the sum check rejects the carry control (M167 REVIEW, Errors 1,
`ctl_carry`), whose products cancel if codes are added with a carry. -/
def CertSum_witness_carry : Prop :=
  checkSum Witness.carry = false

end QS
