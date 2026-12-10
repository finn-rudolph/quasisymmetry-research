module

public import QS.Data.ChartJetField
public import QS.Data.ChartJetR5
public import QS.Data.ChartJetR6

namespace QS.Cert.ChartJet

public theorem step_r5 : checkDeriv B 4 comps r5
    (addP (shiftP 64 0 r6) (shiftP (-512) 4295230468 r5)) = true := by decide +kernel

end QS.Cert.ChartJet
