module

public import QS.Data.ChartJetField
public import QS.Data.ChartJetS2
public import QS.Data.ChartJetS3

namespace QS.Cert.ChartJet

public theorem step_s2 : checkDeriv B 1 comps s2
    (addP (shiftP 64 0 s3) (shiftP (-512) 1099511890948 s2)) = true := by decide +kernel

end QS.Cert.ChartJet
