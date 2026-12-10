module

public import QS.Data.CertDetC6

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertDetSound`: the check fails with the claimed determinant -90721. -/
def CertDet_witness_control : Prop :=
  detCheck Data.C6.c6_control = false

end QS
