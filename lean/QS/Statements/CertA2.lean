module

public import QS.Defs.TStarRows8

@[expose] public section

namespace QS

open TStar

/-- M163, `swarm/M163/lane/result.md` §1, Theorem A, second identity.
R₅ (H22) equals the second tabulated combination, with coefficient 1/4 on DR₁. -/
def CertA2 : Prop :=
  ∀ k : Constants ℂ, row8 k 5 = upperRowExpansion k 1

end QS
