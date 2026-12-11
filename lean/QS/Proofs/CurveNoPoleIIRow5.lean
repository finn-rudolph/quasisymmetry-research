module

public import QS.Proofs.CurveNoPoleIIRowCheck
public import QS.Data.M155ClearingR5H22

public import QS.Data.CurveNoPoleIIHorner5

namespace QS.CurveNoPoleIIProof
open Cert

-- Evaluate the grouping of the raw row in all 38 independent letters.
set_option maxHeartbeats 4000000 in
public theorem row5_numerator : numeratorCheck CurveNoPoleIIHorner5.expression
    Data.M155ClearingR5H22.source.num = true := by decide +kernel

-- Substitute the certified chart fractions after collecting the highest jets.
set_option maxHeartbeats 4000000 in
public theorem row5_check : factoredCheck ⟨Upper.X5,32768,4⟩ CurveNoPoleIIHorner5.expression
    Data.M155ClearingR5H22.source.den = true := by decide +kernel

end QS.CurveNoPoleIIProof
