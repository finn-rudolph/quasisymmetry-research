module

public import QS.Data.ChartJetField
public import QS.Data.ChartJetR4
public import QS.Data.ChartJetR5

namespace QS.Cert.ChartJet

public theorem step_r4 : checkDeriv B 3 comps r4
    (addP (shiftP 64 0 r5) (shiftP (-512) 4295230468 r4)) = true := by decide +kernel

end QS.Cert.ChartJet
