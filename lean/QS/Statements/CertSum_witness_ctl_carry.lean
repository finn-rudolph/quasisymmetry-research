module

public import QS.Defs.CertCheck
public import QS.Data.CertWitness

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertSumSound` (`lean/statements/CertSound.md`, Witnesses): the sum check rejects M167's
`ctl_carry` with its own codes (`swarm/M167/review/controls.py` l. 46-49), whose products cancel if codes are
added with a carry. -/
def CertSum_witness_ctl_carry : Prop :=
  checkSum Witness.ctl_carry = false

end QS
