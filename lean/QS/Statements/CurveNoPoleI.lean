module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- Alternative 1 of graph fact c398917b ((R5) for algebraic orbits) at `h_F ≠ 0`: no pole of
type (i) (`swarm/X75/result.md`, table, row 1; `swarm/X75/alt1.md`; the ten certificates
`swarm/M155/cert/alt1_*.json`, whose `case_split` and `chart` give the hypotheses; M155 REVIEW
verdict 4), with the four rows of M163 Theorem A.
For complex constants with `δ h_F ≠ 0`, a moving `D`-stable prime `I ⊇ J` of transcendence
degree 1 has no place `ν` with `ν t > 0` at which `x` is bounded and either `ℓ - x` or
`ℓ - 2x` tends to `0` with `c - d` bounded (bounded spin, `R = 1, 2`), or `ℓ - 2x` or
`3ℓ - 4x` tends to `0` with `c - d` having a pole of order exactly `ν t / 2` (square-root spin,
`R = 2, 4/3`). -/
def CurveNoPoleI : Prop :=
  ∀ k : Constants ℂ, k.dl * k.hF ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I → Moving k I → trdegMod I = 1 →
      ∀ ν : AddValuation (FunctionField I) (WithTop ℤ), IsPlace ν →
        let val : ChartRing → WithTop ℤ := fun f => ν (toFF I f)
        let t : ChartRing := coord .t
        let x : ChartRing := xMean k
        let l : ChartRing := ell k
        let w : ChartRing := coord .c - coord .d
        0 < val t → 0 ≤ val x →
        ((0 < val (l - x) ∨ 0 < val (l - 2 * x)) ∧ 0 ≤ val w) ∨
          ((0 < val (l - 2 * x) ∨ 0 < val (3 * l - 4 * x)) ∧ 2 • val w + val t = 0) →
        False

end QS
