module

public import QS.Statements.CertSumSound
import QS.Lib.CertSum

public theorem QS.CertSumSound.proof : QS.CertSumSound := by
  intro cs h A _ x
  exact Cert.checkSum_sound x cs h
