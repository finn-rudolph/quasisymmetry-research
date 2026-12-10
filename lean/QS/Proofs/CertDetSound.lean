module

public import QS.Statements.CertDetSound
import QS.Lib.CertDetLoop

public theorem QS.CertDetSound.proof : QS.CertDetSound := Cert.detCheck_sound
