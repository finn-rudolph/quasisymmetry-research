module

import QS.Data.CertPlaceStatic
import QS.Data.CertPlaceRegular
import QS.Data.CertPlaceCurve

/-! Referee probes (X99 review): do the witnesses' controls fail for the reason they state?
Every `example` is expected to pass; each is a kernel check of one Boolean fact. -/

open QS.Cert.Place QS.Cert.Place.Examples

/-! ### Curve: `curveDaShort` (t cut at p^1) -/

-- The same request with order -1 alone passes: the computation succeeds, no reciprocal fails.
example : checkSeries .curve { curveDaShort with expected := [Poly.zero] } = true := by decide +kernel

-- The computed precision of the residual is 0: order 0 is not below it.
example : (curveDaShort.compute .curve).map (·.cut) = some (some 0) := by decide +kernel

-- In the accepted chart (t cut at p^10) the precision is above order 0.
example : (curveDa.compute .curve).any (fun w => Order.below 0 w.cut) = true := by decide +kernel

/-! ### Curve: wrong sign of the twist -/

-- The difference with the wrong sign keeps the precision at least 6 (resp. 5) ...
example : ((curveTwistWrong 1).compute .curve).any (fun w => Order.atMost (some 6) w.cut) = true := by
  decide +kernel
example : ((curveTwistWrong 2).compute .curve).any (fun w => Order.atMost (some 5) w.cut) = true := by
  decide +kernel

-- ... and has a listed coefficient below it: rejected for a nonzero coefficient, not for precision.
example : ((curveTwistWrong 1).compute .curve).any (fun w => w.terms.any (·.1 < 6)) = true := by
  decide +kernel
example : ((curveTwistWrong 2).compute .curve).any (fun w => w.terms.any (·.1 < 5)) = true := by
  decide +kernel

-- The correct sign: the difference has no listed term at all and precision at least 6.
example : ((curveTwist 1).compute .curve).any (fun w => w.terms.isEmpty && Order.atMost (some 6) w.cut)
    = true := by decide +kernel

-- The computed precisions are exactly p^6 and p^5, as the English text says.
example : ((curveTwist 1).compute .curve).map (·.cut) = some (some 6) := by decide +kernel
example : ((curveTwist 2).compute .curve).map (·.cut) = some (some 5) := by decide +kernel

/-! ### Regular: `regQHigher` and `regInverse` -/

-- Q's computed window starts at order 1, so a request from order 2 fails on the lower coefficient.
example : (regQ.compute regMode).map (fun w => w.terms.head?.map (·.1)) = some (some 1) := by decide +kernel

-- Q read one order too high with the true coefficient of order 2 is still rejected.
example : checkSeries regMode (regularCert regQExpr 2 (((regQ.compute regMode).getD Window.zero).atOrder 2))
    = false := by decide +kernel

-- `regInverse` passes when no inverse pair is declared: its only defect is the inverse symbol ci0.
example : (match regMode with
    | .regular _ ds => checkSeries (.regular [] ds) regInverse
    | .curve => false) = true := by decide +kernel

/-! ### Static: the zero polynomial `t ti - 1` -/

-- Discriminating control: the form `t ti - 1` itself (what a checker without Laurent normalization would
-- accept at weight 0, since w t + w ti = 0) is rejected.
example : chartWeights staticWeights cancelZero 0 cancelZero = false := by decide +kernel
