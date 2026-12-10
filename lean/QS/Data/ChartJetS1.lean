module

public import QS.Defs.CertCheck

/-! Packed normalized jet arithmetic from lean/gen/chart_jets.py. -/

@[expose] public section

namespace QS.Cert.ChartJet

noncomputable section

def s1_0 : CPoly :=
  [(Int.ofNat (nat_lit 1), nat_lit 1099511627776)]

def s1 : CPoly := List.flatten [s1_0]

def s1Den : ℕ := 1

end
end QS.Cert.ChartJet
