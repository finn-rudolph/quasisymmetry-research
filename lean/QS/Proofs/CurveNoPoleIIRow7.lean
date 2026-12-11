module

public import QS.Proofs.CurveNoPoleIIRowCheck
public import QS.Data.M155ClearingR7H40

public import QS.Data.CurveNoPoleIIHorner7

namespace QS.CurveNoPoleIIProof
open Cert

-- Evaluate the grouping of the raw row in all 38 independent letters.
set_option maxHeartbeats 4000000 in
public theorem row7_numerator : numeratorCheck CurveNoPoleIIHorner7.expression
    Data.M155ClearingR7H40.source.num = true := by decide +kernel

-- Substitute the certified chart fractions after collecting the highest jets.
set_option maxHeartbeats 4000000 in
public theorem row7_check : factoredCheck ⟨Upper.X7,196608,4⟩ CurveNoPoleIIHorner7.expression
    Data.M155ClearingR7H40.source.den = true := by decide +kernel

end QS.CurveNoPoleIIProof
