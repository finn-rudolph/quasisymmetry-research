module

public import QS.Statements.CertCurveCoeffSound
import QS.Lib.CertCurveCheck

namespace QS
open Cert.Place

public theorem CertCurveCoeffSound.proof : CertCurveCoeffSound := by
  intro c x args v hx hv
  have hm := fun w => @curve_compute c x args v hx hv w
  exact ⟨curve_series_result hm, fun _ hc => curve_field_result hm hc⟩

end QS
