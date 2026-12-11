module

public import QS.Proofs.CurveNoPoleIIRowCheck
public import QS.Data.M155ClearingR2W21

public import QS.Data.CurveNoPoleIIHorner2

namespace QS.CurveNoPoleIIProof
open Cert

-- Evaluate the grouping of the raw row in all 38 independent letters.
set_option maxHeartbeats 4000000 in
public theorem row2_numerator : numeratorCheck CurveNoPoleIIHorner2.expression
    Data.M155ClearingR2W21.source.num = true := by decide +kernel

-- Substitute the certified chart fractions after collecting the highest jets.
set_option maxHeartbeats 4000000 in
public theorem row2_check : factoredCheck ⟨Upper.row2Packed,1024,4⟩ CurveNoPoleIIHorner2.expression
    Data.M155ClearingR2W21.source.den = true := by decide +kernel

end QS.CurveNoPoleIIProof
