module

import QS.Proofs.TransverseInvPath
import QS.Proofs.AlgFastBranchPrincipal

#print axioms QS.ParticularAlg.Fast.Branch.LargeTilt.exclude
#print axioms QS.ParticularAlg.Fast.Branch.principal

namespace QS.RankTransverse.V

#print axioms Path.projective
#print axioms Path.no_other
#print axioms Path.conic_limit
#print axioms Path.iso_limit
#print axioms Path.principal_direction

-- In the order used by norm_algebraic, the generic pole tests give the
-- bounds for the dimension argument, then the principal direction follows.
example [CharZero LField] {z : Jet LField} {J : LField} (h : Path z) (hj : J^2 = -1)
    (hg : Transcendental (z.base J) z.G) : Fast.Principal z J := by
  have limits := Fast.limits h.toFlow hj (fun _ => h.projective hj) (fun _ => h.no_other hj hg)
  exact h.principal_direction hj hg (Fast.surface h.toFlow hj hg limits)

end QS.RankTransverse.V
