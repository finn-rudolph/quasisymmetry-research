module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- First leaf of graph fact 90f798f4 ((R5) for constant curvature):
`swarm/X73/constant_curvature.md`, "Algebraicity follows at level four" (the resultant
`398856092112` of `swarm/X73/constant_curvature_certificate.py`), in chart form, with the four
rows of M163 Theorem A.
For complex constants with `δ ≠ 0`, a moving `D`-stable prime `I ⊇ J` modulo which `t` is
constant has transcendence degree at most 1 (a moving invariant subvariety of constant
curvature in the zero set of the rows is a curve). -/
def ConstCurvAlgebraic : Prop :=
  ∀ k : Constants ℂ, k.dl ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I → Moving k I →
      ConstMod I (coord .t) → trdegMod I ≤ 1

end QS
