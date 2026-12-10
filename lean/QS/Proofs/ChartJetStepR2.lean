module

public import QS.Data.ChartJetField
public import QS.Data.ChartJetR1
public import QS.Data.ChartJetR2

namespace QS.Cert.ChartJet

public theorem step_r1 : checkDeriv B 0 comps r1
    (addP (shiftP 16 0 r2) (shiftP (-512) 4295230468 r1)) = true := by decide +kernel

end QS.Cert.ChartJet
