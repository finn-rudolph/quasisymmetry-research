module

public import QS.Data.CertElimC8

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertCoprimeSound`: the check fails with one coefficient of S₂ changed, and with the second pair
replaced by the first (not coprime). -/
def CertCoprime_witness_control : Prop :=
  coprimeCheck Data.C8.gcd_control_coef = false ∧ coprimeCheck Data.C8.gcd_control_pair = false

end QS
