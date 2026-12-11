module

public import QS.Proofs.CurveNoPoleISourceRows

namespace QS.CurveNoPoleIProof.SourceRow

-- The raw jet substitution expands before comparison with the packed row.
set_option maxRecDepth 32000 in
set_option maxHeartbeats 3000000 in
public theorem compare1 : compare 1 = true := by decide +kernel

end QS.CurveNoPoleIProof.SourceRow
