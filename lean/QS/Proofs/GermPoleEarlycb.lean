module

public import QS.Proofs.GermPoleRowStages

namespace QS.GermPole

set_option maxRecDepth 32768 in
-- Compare the polarized row before or after the high-jet substitution.
set_option maxHeartbeats 32000000 in
public theorem earlyCB : earlyCheck .C .B = true := by decide +kernel

end QS.GermPole
