module

public import QS.Data.ChartJetField
public import QS.Defs.TStarSystem
public import QS.Defs.CertTable

public section

namespace QS.Cert.ChartJet

open TStar

theorem component0 : checkTable x91Alph 263171 512 Data.D_t F0 = true := by decide +kernel

theorem component1 : checkTable x91Alph 262916 512 Data.D_c F1 = true := by decide +kernel

theorem component2 : checkTable x91Alph 197636 512 Data.D_d F2 = true := by decide +kernel

theorem component3 : checkTable x91Alph 263172 512 Data.D_a F3 = true := by decide +kernel

theorem component4 : checkTable x91Alph 263172 16 Data.D_u F4 = true := by decide +kernel

theorem component5 : checkTable x91Alph 263172 16 Data.D_v F5 = true := by decide +kernel

theorem component6 : checkTable x91Alph 263172 1 Data.D_e F6 = true := by decide +kernel

end QS.Cert.ChartJet
