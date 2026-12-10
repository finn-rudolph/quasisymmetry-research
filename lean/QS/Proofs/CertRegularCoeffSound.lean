module

public import QS.Statements.CertRegularCoeffSound
import QS.Lib.CertRegularCongruence
import Mathlib.Algebra.CharP.Algebra

namespace QS
open Cert.Place

public theorem CertRegularCoeffSound.proof : CertRegularCoeffSound := by
  intro ps ds c F _ _ ν δ hp _ T hT hpos _ x args hx hpairs hds hargs hv
  letI : CharZero F := charZero_of_injective_algebraMap (algebraMap ℂ F).injective
  have hm := fun w => @regular_compute F _ _ _ c ps ds x args T hT δ hpairs hds hargs hv w
  exact ⟨regular_series_result ν hp hT hpos hx hm, regular_field_result hm⟩

end QS
