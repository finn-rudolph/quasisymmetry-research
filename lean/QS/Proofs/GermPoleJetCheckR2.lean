module

public import QS.Proofs.GermPoleJetCheck

namespace QS.GermPole

set_option maxRecDepth 32768 in
-- Expand the cleared source at the packed chart jets, up to the 2,726-term fifth jet.
set_option maxHeartbeats 16000000 in
public theorem sourceCheckR2 : Source.R2.check = true := by decide +kernel

end QS.GermPole
