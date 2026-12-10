module

public import QS.Data.ChartJetField
public import QS.Data.ChartJetS3
public import QS.Data.ChartJetS4

namespace QS.Cert.ChartJet

public theorem step_s3 : checkDeriv B 2 comps s3
    (addP (shiftP 64 0 s4) (shiftP (-512) 1099511890948 s3)) = true := by decide +kernel

end QS.Cert.ChartJet
