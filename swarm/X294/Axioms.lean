module

import QS.Lib.AlgFixedVerticalOrder
import QS.Proofs.AlgFixedVertical
import QS.Proofs.AlgFastBranchPoleTests
import QS.Proofs.TransverseFixedVertical

#print axioms QS.FixedVertical.component_order
#print axioms QS.FixedVertical.localize
#print axioms QS.FixedVertical.Frame.Regular.axis
#print axioms QS.FixedVertical.Frame.Axis.exclude
#print axioms QS.Conic20.Fixed.axis
#print axioms QS.Conic20.Fixed.of_rigid
#print axioms QS.ParticularAlg.Fast.Branch.Isotropic.tilt
#print axioms QS.ParticularAlg.Fast.Branch.Vertical.axis
#print axioms QS.ParticularAlg.Fast.Branch.Vertical.fixed
#print axioms QS.RankTransverse.V.Fast.vertical_fixed

namespace QS.RankTransverse.V

open Fast Fast.Projective

-- The vertical subcase supplied to Path.no_other.
example [CharZero LField] {z : Jet LField} {J W : LField} {v : MixedArc.Place LField}
    (h : Path z) (hj : J^2 = -1) (r : QS.Isotropic.Rigid) (q : Generic z J v)
    (hw : W ≠ 0) (_pole : v.ord W < 0) (hd : (chart z W).bounded v)
    (_hu : v.Small (chart z W).u 0)
    (_vert : v.Small (chart z W).x 0 ∧ v.Small (chart z W).t 0 ∧
      v.Small ((chart z W).s^2+4*(chart z W).a^4) 0)
    (ha : ¬ v.Small (chart z W).a 0) : False :=
  vertical_fixed h hj r q hw hd ha

end QS.RankTransverse.V
