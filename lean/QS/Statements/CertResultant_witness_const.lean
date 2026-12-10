module

public import QS.Data.CertElimX73

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertResultantSound` (`lean/statements/CertElimDet.md`) for an eliminant with no variables
(`r = 0`): [90f798f4]'s constant resultant (`swarm/X73/constant_curvature_certificate.py` l. 25-27),
`Res_v(f, h) = (-24)³ · 398856092112`, passes the head check and its single point; the same with the constant
changed by 1 fails. -/
def CertResultant_witness_const : Prop :=
  (resHead Data.X73.resConst = true ∧ ∀ w ∈ resPoints Data.X73.resConst, resAt Data.X73.resConst w = true) ∧
    ¬ (resHead Data.X73.resConst_control = true ∧
      ∀ w ∈ resPoints Data.X73.resConst_control, resAt Data.X73.resConst_control w = true)

end QS
