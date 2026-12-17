module

import QS.Proofs.TransverseSmallConic

namespace QS.RankTransverse.V
open Fast
variable [CharZero LField]

/-- Strip just the angular conic from the first disjunction, using
the witnesses and bounds supplied by the actual Other hypothesis. -/
example {z : Jet LField} {J : LField} {v : MixedArc.Place LField}
    (h : Path z) (q : Generic z J v) (a : Other z v) :
    ∃ W ∈ ({z.X,z.T,Projective.radial z,Projective.angular z} : Set LField),
      W ≠ 0 ∧ v.ord W < 0 ∧ (chart z W).bounded v ∧
      (chart z W).exceptional v ∧ ¬(chart z W).conic v := by
  obtain ⟨W,hw,nw,lo,m,e⟩ := a
  exact ⟨W,hw,nw,lo,m,e,h.small_conic q hw nw lo m e.1⟩

#print axioms Fast.Projective.SmallConic.pressure_row
#print axioms Fast.Projective.SmallConic.System.vanish
#print axioms Correct.small_conic
#print axioms Path.small_conic

end QS.RankTransverse.V
