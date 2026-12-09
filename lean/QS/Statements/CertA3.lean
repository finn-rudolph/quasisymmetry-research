module

public import QS.Defs.TStarRows8

@[expose] public section

namespace QS

open TStar

/-- M163, `swarm/M163/lane/result.md` §1, Theorem A, third identity.
R₆ (H31) equals the third tabulated combination, with coefficients 1/(6t) on DR₁ and 1/6 on DR₂. -/
def CertA3 : Prop :=
  ∀ k : Constants ℂ, row8 k 6 = upperRowExpansion k 2

end QS
