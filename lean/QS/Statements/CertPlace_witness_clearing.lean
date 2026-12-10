module

public import QS.Data.CertPlaceClearing

@[expose] public section

namespace QS

open Cert.Place Cert.Place.Examples

/-- Clause T's clearing on real data (`swarm/M155/cert/alt1_R2_sqrt_finite_W0p1.json`, residuals R0_Xi,
R1_W12 (cleared by `t`) and C3 = -c d t (D(u) - D_u); English text `lean/statements/CertPlaceSound.md`,
Witnesses). The checker accepts the three cleared forms in the twisted jets; it rejects a changed coefficient,
R1_W12 without its factor t, and C3 without its factor c. -/
def CertPlace_witness_clearing : Prop :=
  checkClearing clearR0 = true ∧
  checkClearing clearR0Changed = false ∧
  checkClearing clearR1 = true ∧
  checkClearing clearR1Short = false ∧
  checkClearing clearC3 = true ∧
  checkClearing clearC3Short = false

end QS
