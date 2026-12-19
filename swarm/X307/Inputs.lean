module

import QS.Proofs.TransverseSmallConic
import QS.Proofs.TransverseVerticalBeta
import QS.Proofs.TransverseFixedVertical
import QS.Proofs.TransverseLargeTiltEnd
import QS.Proofs.TransverseIsolated
import QS.Proofs.AlgIsotropicRead
import QS.Proofs.AlgLargeTiltTest

-- The tests precede the assembly and the bounds used to prove the surface property.
assert_not_imported QS.Proofs.TransverseInvPath QS.Proofs.TransverseAlgAngular
assert_not_exists QS.RankTransverse.V.Path.no_other QS.RankTransverse.V.Fast.limits

#print axioms QS.LargeTilt.Inputs.signed
#print axioms QS.LargeTilt.Inputs.origin
#print axioms QS.LargeTilt.Inputs.endpoint
#print axioms QS.ParticularAlg.Fast.Branch.LargeTilt.prepared
#print axioms QS.RankTransverse.V.PureX.prepared

namespace QS.RankTransverse.V

#print axioms Path.small_conic
#print axioms Fast.vertical_beta
#print axioms Fast.vertical_line
#print axioms Fast.Angle.limit
#print axioms Fast.vertical_fixed
#print axioms Path.pure_x
#print axioms Path.isolated

end QS.RankTransverse.V
