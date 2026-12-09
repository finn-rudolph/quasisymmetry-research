module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- Alternative 2 of graph fact c398917b ((R5) for algebraic orbits): no pole of type (ii)
(`swarm/X75/result.md`, table, row 2, with `swarm/X75/arclength.md` and `swarm/X75/alt2.md`;
the certificate `swarm/M152/cert/curve_ii_full.json`, M152 REVIEW verdict 1), stated at
`δ h_F ≠ 0` only (the sources: `δ ≠ 0`), with the four rows of M163 Theorem A.
For complex constants with `δ h_F ≠ 0`, a moving `D`-stable prime `I ⊇ J` of transcendence
degree 1 has no place `ν` with `ν t > 0` at which `x` and `c - d` are bounded and
`ℓ² / k = t ℓ²` tends to `-1`. -/
def CurveNoPoleII : Prop :=
  ∀ k : Constants ℂ, k.dl * k.hF ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I → Moving k I → trdegMod I = 1 →
      ∀ ν : AddValuation (FunctionField I) (WithTop ℤ), IsPlace ν →
        let val : ChartRing → WithTop ℤ := fun f => ν (toFF I f)
        let t : ChartRing := coord .t
        0 < val t → 0 ≤ val (xMean k) → 0 ≤ val (coord .c - coord .d) →
        0 < val (t * ell k ^ 2 + 1) → False

end QS
