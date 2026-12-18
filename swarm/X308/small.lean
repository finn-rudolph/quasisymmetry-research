module

import QS.Proofs.PlaceMixtureSum

namespace QS.PressurePlace.LiftJet.Spin.Pull.Branch

open Cert Face

#print axioms cleaned_eval
#print axioms normalized_zero
#print axioms coeff_zero
#print axioms detSound

private noncomputable def previous (b : Branch) (p : CPoly) :=
  (rebase b.subst (substitute vector 39 p)).poly.filter (fun t => decide (t.1 ≠ 0))

-- Compare the original and balanced expansions on two small input prefixes.
set_option maxRecDepth 8192
example : (main.cleaned (cleanM.take 8) = previous .main (cleanM.take 8)) := by
  decide +kernel
example : (exceptional.cleaned (rowC.take 8) = previous .exceptional (rowC.take 8)) := by
  decide +kernel

end QS.PressurePlace.LiftJet.Spin.Pull.Branch
