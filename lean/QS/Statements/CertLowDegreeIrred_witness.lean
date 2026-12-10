module

public import QS.Data.CertIrredC4

@[expose] public section

namespace QS

open Cert Cert.C4

/-- M148 fam_bc.sing C4. Both actual inputs pass. The controls have a rational
root, a linear factor that reduces to one, and a repeated quadratic factor. -/
def CertLowDegreeIrred_witness : Prop :=
  checkLowDegreeIrred cubic = true ∧ checkLowDegreeIrred quadratic = true ∧
  checkLowDegreeIrred withRoot = false ∧ checkLowDegreeIrred degreeDrop = false ∧
  checkLowDegreeIrred quarticSquare = false

end QS
