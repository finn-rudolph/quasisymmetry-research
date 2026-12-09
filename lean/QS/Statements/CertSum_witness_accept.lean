module

public import QS.Defs.CertTable
public import QS.Data.CertWitness
public import QS.Data.TStar4

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertSumSound` (`lean/statements/CertSound.md`, Witnesses): the sum check accepts a real
certificate, M167's A1L2 (Theorem A's identity A1 with sixteen polynomial variables set to 0). -/
def CertSum_witness_accept : Prop :=
  checkSum Witness.a1l2 = true

end QS
