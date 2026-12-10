module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- Alternative 3 of graph fact c398917b ((R5) for algebraic orbits): no pole of type (iii)
(`swarm/X75/result.md`, table, row 3; `swarm/X75/alt3.md`; the certificates
`swarm/M155/cert/alt3_first_exponent.json`, `alt3_finite.json`, whose `case_split` and `chart`
give the hypotheses; M155 REVIEW verdict 5), stated at `δ h_F ≠ 0` only (the sources: `δ ≠ 0`),
with the four rows of M163 Theorem A.
For complex constants with `δ h_F ≠ 0`, a moving `D`-stable prime `I ⊇ J` of transcendence
degree 1 has no place `ν` with `ν t > 0` at which `x` has a pole of order exactly `ν t / 2` and
`ℓ` and `c - d` have poles of order at most `ν t / 2`. -/
def CurveNoPoleIII : Prop :=
  ∀ k : Constants ℂ, k.dl * k.hF ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I → Moving k I → trdegMod I = 1 →
      ∀ ν : AddValuation (FunctionField I) (WithTop ℤ), IsPlace ν →
        let val : ChartRing → WithTop ℤ := fun f => ν (toFF I f)
        let t : ChartRing := coord .t
        0 < val t → 2 • val (xMean k) + val t = 0 → 0 ≤ 2 • val (ell k) + val t →
        0 ≤ 2 • val (coord .c - coord .d) + val t → False

end QS
