module

public import QS.Data.ChartJetField
public import QS.Data.ChartJetR2
public import QS.Data.ChartJetR3

namespace QS.Cert.ChartJet

public theorem step_r2 : checkDeriv B 1 comps r2
    (addP (shiftP 64 0 r3) (shiftP (-512) 4295230468 r2)) = true := by decide +kernel

end QS.Cert.ChartJet
