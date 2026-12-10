module

public import QS.Data.CertPlaceRegular

@[expose] public section

namespace QS

open Cert.Place Cert.Place.Examples

/-- Kind 10 at a regular place on real data (`swarm/M152/cert/dreg_a5f03b8f_first.json`, the congruence
pilot; English text `lean/statements/CertPlaceSound.md`, Witnesses). The checker accepts the three stored
lowest coefficients (Da, Dv at order 0, Q at order 1), the certificate's closing identity and its four field
checks as exact zeros; it rejects a changed coefficient of Dv, Q read one order too high, and a coefficient
with an inverse symbol (`ci0`, beside the accepted `c0`). -/
def CertPlace_witness_regular : Prop :=
  checkSeries regMode regDa = true ∧
  checkSeries regMode regDv = true ∧
  checkSeries regMode regQ = true ∧
  regularClosing = true ∧
  regularFieldChecks.all (fun e => checkField regMode (regularCert e 0 Poly.zero) none) = true ∧
  checkSeries regMode regDvChanged = false ∧
  checkSeries regMode regQHigher = false ∧
  checkSeries regMode regPlain = true ∧
  checkSeries regMode regInverse = false

end QS
