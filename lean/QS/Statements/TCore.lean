module

public import QS.Defs.TStarPrimes

@[expose] public section

namespace QS

open TStar

/-- (T) at `h_F ≠ 0`, graph fact a282cf5c, in the ideal form of M156 (C4)
(`swarm/M156/composition.tex` §1) with the four rows of M163 Theorem A; English text
`lean/statements/TCore.md`.
For complex constants with `δ h_F ≠ 0`: a prime ideal of the chart ring that contains the four
rows and all their iterated derivatives, is `D`-stable and is moving has transcendence degree
less than 2 (no moving invariant subvariety of dimension at least 2 in the zero set of the
rows). -/
def TCore : Prop :=
  ∀ k : Constants ℂ, k.dl * k.hF ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I → Moving k I →
      trdegMod I < 2

end QS
