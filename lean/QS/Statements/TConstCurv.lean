module

public import QS.Defs.TStarPrimes

@[expose] public section

namespace QS

open TStar

/-- (P5) of `statements/N_proof_nodes.md` §5 (graph fact 90f798f4 in its chart form), at
`δ ≠ 0`, with the four rows of M163 Theorem A; English text `lean/statements/TConstCurv.md`.
For complex constants with `δ ≠ 0`: a prime ideal of the chart ring that contains the four rows
and all their iterated derivatives, is `D`-stable, and modulo which the coordinate `t` is
constant, is not moving (an invariant subvariety of constant curvature in the zero set of the
rows consists of zeros of `D`). -/
def TConstCurv : Prop :=
  ∀ k : Constants ℂ, k.dl ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I →
      ConstMod I (coord .t) → ¬ Moving k I

end QS
