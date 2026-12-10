module

public import QS.Data.CertPlaceCurve

@[expose] public section

namespace QS

open Cert.Place Cert.Place.Examples

/-- Kind 10 at a curve place on real data (`swarm/M152/cert/curve_ii_full.json`, type (ii), residual
D(a) - D_a; English text `lean/statements/CertPlaceSound.md`, Witnesses). With t cut at p^10 as in M155's
second pass, the checker accepts the coefficient 0 at order -1 and the stored coefficient at order 0; it
rejects a changed coefficient, and the same request when t is cut at p^1 (order 0 then lies beyond the
computed precision). In the same chart, the twisted derivatives `c_[1]`, `c_[2]` (`(D - σ) ^ k c`) agree with
`D` and `σ` written out to the computed precision (p^6, p^5); with the wrong sign (`(D + σ) ^ k c`) they do
not. -/
def CertPlace_witness_curve : Prop :=
  checkSeries .curve curveDa = true ∧
  checkSeries .curve curveDaChanged = false ∧
  checkSeries .curve curveDaShort = false ∧
  checkField .curve (curveTwist 1) (some 6) = true ∧
  checkField .curve (curveTwist 2) (some 5) = true ∧
  checkField .curve (curveTwistWrong 1) (some 6) = false ∧
  checkField .curve (curveTwistWrong 2) (some 5) = false

end QS
