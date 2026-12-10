module

public import QS.Data.ChartJetField
public import QS.Data.ChartJetS4
public import QS.Data.ChartJetS5

namespace QS.Cert.ChartJet

public theorem step_s4 : checkDeriv B 3 comps s4
    (addP (shiftP 64 0 s5) (shiftP (-512) 1099511890948 s4)) = true := by decide +kernel

end QS.Cert.ChartJet
