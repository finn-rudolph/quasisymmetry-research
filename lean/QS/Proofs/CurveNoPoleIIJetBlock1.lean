module

public import QS.Data.CurveNoPoleIIJetBlock1
public import QS.Data.ChartJetS5
public import QS.Data.ChartJetField

namespace QS.CurveNoPoleIIProof
open Cert Cert.ChartJet

-- Reduce one of the eleven 256-term derivative blocks at a time.
set_option maxHeartbeats 4000000 in
public theorem jetBlock1_check : checkDeriv B 4 comps s5_1 jetBlock1 = true := by
  decide +kernel

end QS.CurveNoPoleIIProof
