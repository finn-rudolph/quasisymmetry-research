module

public import QS.Data.CurveNoPoleIIJetBlock8
public import QS.Data.ChartJetS5
public import QS.Data.ChartJetField

namespace QS.CurveNoPoleIIProof
open Cert Cert.ChartJet

-- Reduce one of the eleven 256-term derivative blocks at a time.
set_option maxHeartbeats 4000000 in
public theorem jetBlock8_check : checkDeriv B 4 comps s5_8 jetBlock8 = true := by
  decide +kernel

end QS.CurveNoPoleIIProof
