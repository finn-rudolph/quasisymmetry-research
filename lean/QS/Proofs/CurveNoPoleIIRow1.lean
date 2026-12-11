module

public import QS.Proofs.CurveNoPoleIIRowCheck
public import QS.Data.M155ClearingR1W12

public import QS.Data.CurveNoPoleIIHorner1

namespace QS.CurveNoPoleIIProof
open Cert

-- Evaluate the grouping of the raw row in all 38 independent letters.
set_option maxHeartbeats 4000000 in
public theorem row1_numerator : numeratorCheck CurveNoPoleIIHorner1.expression
    Data.M155ClearingR1W12.source.num = true := by decide +kernel

-- Substitute the certified chart fractions after collecting the highest jets.
set_option maxHeartbeats 4000000 in
public theorem row1_check : factoredCheck ⟨Upper.row1Packed,1024,4⟩ CurveNoPoleIIHorner1.expression
    Data.M155ClearingR1W12.source.den = true := by decide +kernel

end QS.CurveNoPoleIIProof
