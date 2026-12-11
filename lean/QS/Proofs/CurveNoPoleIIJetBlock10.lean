module

public import QS.Data.CurveNoPoleIIJetBlock10
public import QS.Data.ChartJetS5
public import QS.Data.ChartJetField

namespace QS.CurveNoPoleIIProof
open Cert Cert.ChartJet

-- Reduce one of the eleven 256-term derivative blocks at a time.
set_option maxHeartbeats 4000000 in
public theorem jetBlock10_check : checkDeriv B 4 comps s5_10 jetBlock10 = true := by
  decide +kernel

end QS.CurveNoPoleIIProof
