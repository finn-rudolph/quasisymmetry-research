module

public import QS.Statements.ConstCurvNoPole
import QS.Proofs.ConstantCurvatureLaurentChart
import QS.Proofs.ConstantCurvaturePoleExclusion
import QS.Proofs.ConstantCurvaturePoleChecks

namespace QS
open TStar.FixedCurvature.Pole

public theorem ConstCurvNoPole.proof : ConstCurvNoPole := by
  intro k hk I hI hj hs hm ht dim ν hv hp
  obtain ⟨g,hg,h,pole⟩ := exists_pole_germ k I hj hs hm ht dim ν hv hp
  exact Boundary.no_pole g h (hg.trans_ne hk) Test.checked pole

end QS
