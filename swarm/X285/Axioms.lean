module

import QS.Lib.AlgVerticalBeta
import QS.Proofs.AlgVerticalBeta
import QS.Proofs.AlgFastBranchPoleTests
import QS.Proofs.TransverseVerticalBeta
import QS.Proofs.TransverseInvPathBase

#print axioms QS.IndependentClock.Beta.Point.linear
#print axioms QS.IndependentClock.Beta.Point.Law.first
#print axioms QS.IndependentClock.Beta.Point.Law.raise
#print axioms QS.IndependentClock.Beta.Point.Law.cycle
#print axioms QS.IndependentClock.Beta.Point.Small.minimum
#print axioms QS.IndependentClock.Beta.Point.Law.exclude
#print axioms QS.Conic20.BetaChart.exclude
#print axioms QS.ParticularAlg.Fast.Branch.Vertical.beta
#print axioms QS.RankTransverse.V.Fast.vertical_beta

namespace QS.RankTransverse.V

open Fast

-- The pure beta case at the pivot of Fast.Other. Leave the other
-- alternatives of Chart.exceptional to the Path.no_other assembly.
example [CharZero LField] {z : Jet LField} {J W : LField} {v : MixedArc.Place LField}
    (h : Path z) (q : Generic z J v)
    (pivot : W ∈ ({z.X,z.T,z.D z.G/(2*z.G),(z.p*z.D z.T-z.T*z.D z.p)/z.G} : Set LField))
    (hw : W ≠ 0) (pole : v.ord W < 0) (hu : v.Small (chart z W).u 0)
    (vert : v.Small (chart z W).x 0 ∧ v.Small (chart z W).t 0 ∧
      v.Small ((chart z W).s^2+4*(chart z W).a^4) 0)
    (ha : v.Small (chart z W).a 0) : False :=
  vertical_beta h.toCorrect q pivot hw pole vert.1 hu vert.2.1 ha vert.2.2

end QS.RankTransverse.V
