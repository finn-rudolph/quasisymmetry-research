module

public import QS.Proofs.CurveNoPoleIIIRowCheck

namespace QS.CurveNoPoleIIIProof

-- The kernel substitutes the jets in all 331 terms of Xi.
set_option maxHeartbeats 16000000 in
public theorem compare_r0xi : Row.r0xi.compare = true := by decide +kernel

end QS.CurveNoPoleIIIProof
