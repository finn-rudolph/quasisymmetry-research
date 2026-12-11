module

public import QS.Data.CurveNoPoleIIJetBlock6
public import QS.Data.ChartJetS5
public import QS.Data.ChartJetField

namespace QS.CurveNoPoleIIProof
open Cert Cert.ChartJet

-- Reduce one of the eleven 256-term derivative blocks at a time.
set_option maxHeartbeats 4000000 in
public theorem jetBlock6_check : checkDeriv B 4 comps s5_6 jetBlock6 = true := by
  decide +kernel

end QS.CurveNoPoleIIProof
