module

public import QS.Proofs.CurveNoPoleIIIRowCheck

namespace QS.CurveNoPoleIIIProof

-- Substitution compares the full true-jet source with its expanded chart polynomial.
set_option maxHeartbeats 24000000 in
public theorem compare_r2w21 : Row.r2w21.compare = true := by decide +kernel

end QS.CurveNoPoleIIIProof
