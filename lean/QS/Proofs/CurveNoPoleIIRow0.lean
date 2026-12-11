module

public import QS.Proofs.CurveNoPoleIIRowCheck
public import QS.Data.M155ClearingR0Xi

namespace QS.CurveNoPoleIIProof
open Cert

-- Expand the raw normalized jets in the Xi equation using their checked fractions.
set_option maxHeartbeats 4000000 in
public theorem row0_check : rowCheck ⟨A1.X0,64,4⟩ Data.M155ClearingR0Xi.cert.source = true := by
  decide +kernel

end QS.CurveNoPoleIIProof
