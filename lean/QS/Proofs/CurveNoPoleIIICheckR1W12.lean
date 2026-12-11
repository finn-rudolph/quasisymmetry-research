module

public import QS.Proofs.CurveNoPoleIIIRowCheck

namespace QS.CurveNoPoleIIIProof

-- Substitution compares the full true-jet source with its expanded chart polynomial.
set_option maxHeartbeats 24000000 in
public theorem compare_r1w12 : Row.r1w12.compare = true := by decide +kernel

end QS.CurveNoPoleIIIProof
