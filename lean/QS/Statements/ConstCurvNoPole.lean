module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- Second leaf of graph fact 90f798f4 ((R5) for constant curvature):
`swarm/X73/constant_curvature.md`, "The pole is impossible" (the faces of
`swarm/X73/constant_curvature_certificate.py`), in chart form, with the four rows of M163
Theorem A.
For complex constants with `δ ≠ 0`, a moving `D`-stable prime `I ⊇ J` of transcendence degree 1
modulo which `t` is constant has no place at which `x = a + δ t / 2` has a pole. -/
def ConstCurvNoPole : Prop :=
  ∀ k : Constants ℂ, k.dl ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I → Moving k I →
      ConstMod I (coord .t) → trdegMod I = 1 →
      ∀ ν : AddValuation (FunctionField I) (WithTop ℤ), IsPlace ν →
        ¬ ν (toFF I (xMean k)) < 0

end QS
