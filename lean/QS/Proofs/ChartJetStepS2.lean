module

public import QS.Data.ChartJetField
public import QS.Data.ChartJetS1
public import QS.Data.ChartJetS2

namespace QS.Cert.ChartJet

public theorem step_s1 : checkDeriv B 0 comps s1
    (addP (shiftP 16 0 s2) (shiftP (-512) 1099511890948 s1)) = true := by decide +kernel

end QS.Cert.ChartJet
