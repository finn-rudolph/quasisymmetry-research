module

public import QS.Data.CertElimC8

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertCoprimeSound` (`lean/statements/CertElimDet.md`): N = 0 C8's closing, the two full guards of
X89 (positions (1,3,5) and (1,2,3)) with the stored factor g² and cofactors coprime mod 65521, passes. -/
def CertCoprime_witness_accept : Prop :=
  coprimeCheck Data.C8.gcd = true

end QS
