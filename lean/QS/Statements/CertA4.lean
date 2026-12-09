module

public import QS.Defs.TStarRows8

@[expose] public section

namespace QS

open TStar

/-- M163, `swarm/M163/lane/result.md` §1, Theorem A, fourth identity.
R₇ (H40) equals the fourth tabulated combination, with coefficients 1/(24t²) on DR₁ and 1/(24t) on DR₂.
Graph: [9229f3d5] (M149 Theorem 1, the same identities; `swarm/M163/REVIEW.md` verdict 1). -/
def CertA4 : Prop :=
  ∀ k : Constants ℂ, row8 k 7 = upperRowExpansion k 3

end QS
