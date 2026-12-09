module

public import QS.Defs.TStarPrimes

@[expose] public section

namespace QS

open TStar

/-- (P4) of `statements/N_proof_nodes.md` §5 (graph fact c398917b in its chart form; M156 (C5)),
stated at `δ h_F ≠ 0` only (the source has `δ ≠ 0`), with the four rows of M163 Theorem A;
English text `lean/statements/TCurve.md`.
For complex constants with `δ h_F ≠ 0`: on a prime ideal of the chart ring of transcendence
degree 1 that contains the four rows and all their iterated derivatives, is `D`-stable and is
moving, the coordinate `t` is constant (a moving invariant curve in the zero set of the rows has
constant curvature). -/
def TCurve : Prop :=
  ∀ k : Constants ℂ, k.dl * k.hF ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I → Moving k I →
      trdegMod I = 1 → ConstMod I (coord .t)

end QS
