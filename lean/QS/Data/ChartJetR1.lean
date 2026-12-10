module

public import QS.Defs.CertCheck

/-! Packed normalized jet arithmetic from lean/gen/chart_jets.py. -/

@[expose] public section

namespace QS.Cert.ChartJet

noncomputable section

def r1_0 : CPoly :=
  [(Int.ofNat (nat_lit 1), nat_lit 4294967296)]

def r1 : CPoly := List.flatten [r1_0]

def r1Den : ℕ := 1

end
end QS.Cert.ChartJet
