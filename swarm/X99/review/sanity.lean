module

import QS.Data.CertPlaceCurve
import QS.Data.CertPlaceRegular

/-! Sanity check for `controls.lean`: the same kind of kernel check on false facts must fail.
Expected: two errors. -/

open QS.Cert.Place QS.Cert.Place.Examples

example : checkSeries .curve curveDaShort = true := by decide +kernel

example : (regQ.compute regMode).map (fun w => w.terms.head?.map (·.1)) = some (some 2) := by decide +kernel
