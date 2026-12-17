module

public import QS.Proofs.AlgStarCompute

/-! Direct identities from the section through order eleven of X158 §3,
including both pivots. There are no tables of intermediate coefficients. -/

namespace QS.ParticularAlg.Fast.Branch.Signed.StarSeries.Compute

-- Substitute six jets into the complete vector field, the transported
-- pressure rows through rate-one order 22, and the pole pivot at order 12.
set_option maxHeartbeats 200000000 in
public theorem direct : (check 23 && pole) = true := by decide +kernel

end QS.ParticularAlg.Fast.Branch.Signed.StarSeries.Compute
