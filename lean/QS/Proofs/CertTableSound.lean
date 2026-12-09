module

public import QS.Statements.CertTableSound
import QS.Lib.CertTable

public theorem QS.CertTableSound.proof : QS.CertTableSound := by
  intro alph s c T P h A _ x z hpos hneg
  exact Cert.checkTable_sound alph s c T P h x z hpos hneg
