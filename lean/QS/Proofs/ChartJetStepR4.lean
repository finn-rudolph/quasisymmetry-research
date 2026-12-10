module

public import QS.Data.ChartJetField
public import QS.Data.ChartJetR3
public import QS.Data.ChartJetR4

namespace QS.Cert.ChartJet

public theorem step_r3 : checkDeriv B 2 comps r3
    (addP (shiftP 64 0 r4) (shiftP (-512) 4295230468 r3)) = true := by decide +kernel

end QS.Cert.ChartJet
