module

import QS.Lib.AlgVerticalLine
import QS.Proofs.AlgVerticalLine
import QS.Proofs.TransverseVerticalLine
import QS.Proofs.AlgFastBranchPoleTests
import QS.Proofs.TransverseInvPathBase

#print axioms QS.IndependentClock.Vertical.Linear.moving
#print axioms QS.IndependentClock.Vertical.first_level
#print axioms QS.IndependentClock.Vertical.gain
#print axioms QS.Conic20.moving_vertical
#print axioms QS.ParticularAlg.Fast.Branch.Vertical.line
#print axioms QS.RankTransverse.V.Fast.Projective.Vertical.radial_bound
#print axioms QS.RankTransverse.V.Fast.Projective.Vertical.angular_bound
#print axioms QS.RankTransverse.V.Fast.Projective.Vertical.quartic_bound
#print axioms QS.RankTransverse.V.Fast.vertical_line
#print axioms QS.RankTransverse.V.Fast.vertical_sign

namespace QS.RankTransverse.V

open QS.MomentField Fast Fast.Projective

-- The vertical subcase of Fast.Other before using any surface bound.
example [CharZero LField] {z : Jet LField} {J W : LField} {v : MixedArc.Place LField}
    (h : Path z) (hj : J^2 = -1) (q : Generic z J v)
    (hw : W ≠ 0) (pole : v.ord W < 0) (hd : (chart z W).bounded v)
    (hu : v.Small (chart z W).u 0)
    (vert : v.Small (chart z W).x 0 ∧ v.Small (chart z W).t 0 ∧
      v.Small ((chart z W).s^2+4*(chart z W).a^4) 0)
    (ha : ¬ v.Small (chart z W).a 0) :
    ∃ j, (j = J ∨ j = -J) ∧ v.Small ((chart z W).s-2*j*(chart z W).a^2) 0 ∧
      v.Small ((chart z W).b+j*(chart z W).a) 0 :=
  vertical_sign h.toCorrect q hj hw pole hd vert.1 hu vert.2.1 ha vert.2.2

-- Both original polar estimates are consequences of the stronger calculations.
variable {F : Type} [Field F] [CharZero F] [Algebra ℝ F] {z : Jet F}

example (h : Correct z) : Lower z 2 (angularError z) := (Vertical.angular_bound h).lower

example (h : Correct z) :
    Lower z 3 (quartic z.X z.p z.T (radial z) (angular z) (second z)) :=
  (Vertical.quartic_bound h).lower

end QS.RankTransverse.V
