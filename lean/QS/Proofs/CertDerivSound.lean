module

public import QS.Statements.CertDerivSound
import QS.Lib.CertDeriv

public theorem QS.CertDerivSound.proof : QS.CertDerivSound := by
  intro B k comps P Q h A _ x δ hF hz
  exact Cert.checkDeriv_sound B k comps P Q h x δ hF hz
