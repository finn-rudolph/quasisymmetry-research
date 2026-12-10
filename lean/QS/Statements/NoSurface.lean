module

public import QS.Defs.TStarPrimes

@[expose] public section

namespace QS

open TStar

/-- `swarm/M176/K4_sheet.md` §2.10 [0e11e0c0], (P3) of `statements/N_proof_nodes.md` §5.
At δ h_F ≠ 0 a moving D-stable prime containing the four-row ideal has dimension different from two. -/
def NoSurface : Prop :=
  ∀ k : Constants ℂ, k.dl * k.hF ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I → Moving k I →
      trdegMod I ≠ 2

end QS
