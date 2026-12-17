module

public import QS.Proofs.ConstantTiltExampleRoot

namespace QS.ConstantTiltExample

-- Perform the complete profile substitution on all three original rows,
-- then the affine change of variables, cofactors and contraction bounds.
set_option maxHeartbeats 32000000 in
public theorem rows : checked := by unfold checked checkBox; decide +kernel

end QS.ConstantTiltExample
