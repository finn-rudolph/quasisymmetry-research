module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- Graph fact 58f63063 (zeros and poles of the curvature on an algebraic orbit), its pole part
at `h_F ≠ 0` in the form of M158's fan (`swarm/M158/result.md` §0 item 2, §2, table of
survivors; the third evidence entry of the fact), with the four rows of M163 Theorem A.
For complex constants with `δ h_F ≠ 0`, a moving `D`-stable prime `I ⊇ J` of transcendence
degree 1 and a place `ν` of its function field with `ν t > 0`, one of four cases holds. Pole
orders are in units of `ν t / 2`; `X`, `L`, `Z` are the leading coefficients of `x`, `ℓ`, `z`.
(i), bounded spin: `X² = h_F`, `L ∈ {X, 2X}`, `z` bounded (then `x`, `ℓ` are units).
(i), the wall: `x`, `ℓ` units, `z` has a pole of order 1, and `L = 2X`, or `L = 4X/3` with
`Z² = 4`.
(ii): `ℓ` has a pole of order 1 with `L² = -1`; `z` is a unit or vanishes to order above 1;
`x` is a unit, or vanishes to order 1 with `X = 2 h_F L`
(M158's `X = 2L` at `h_F = 1`).
(iii): `x` has a pole of order 1 and `L = -2X`; either `z` is bounded and
`(9X² + 1)(583X² - 5) = 0`, or `z` has a pole of order 1, `57904 X² + 3711 = 0` and
`14476 Z² + 119795 = 0`. -/
def CurvePoleCells : Prop :=
  ∀ k : Constants ℂ, k.dl * k.hF ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I → Moving k I → trdegMod I = 1 →
      ∀ ν : AddValuation (FunctionField I) (WithTop ℤ), IsPlace ν →
        let val : ChartRing → WithTop ℤ := fun f => ν (toFF I f)
        let t : ChartRing := coord .t
        let x : ChartRing := xMean k
        let l : ChartRing := ell k
        let z : ChartRing := spin k
        0 < val t →
        (0 < val (x ^ 2 - algebraMap ℂ ChartRing k.hF) ∧
          (0 < val (l - x) ∨ 0 < val (l - 2 * x)) ∧ 0 ≤ val z) ∨
        (val x = 0 ∧ val l = 0 ∧ 2 • val z + val t = 0 ∧
          (0 < val (l - 2 * x) ∨ (0 < val (3 * l - 4 * x) ∧ 0 < val (t * z ^ 2 - 4)))) ∨
        (2 • val l + val t = 0 ∧ 0 < val (t * l ^ 2 + 1) ∧
          (val z = 0 ∨ val t < 2 • val z) ∧
          (val x = 0 ∨ (2 • val x = val t ∧ val t < 2 • val (x - algebraMap ℂ ChartRing (2 * k.hF) * t * l)))) ∨
        (2 • val x + val t = 0 ∧ val x < val (l + 2 * x) ∧
          ((0 ≤ val z ∧
              (0 < val (9 * t * x ^ 2 + 1) ∨ 0 < val (583 * t * x ^ 2 - 5))) ∨
            (2 • val z + val t = 0 ∧ 0 < val (57904 * t * x ^ 2 + 3711) ∧
              0 < val (14476 * t * z ^ 2 + 119795))))

end QS
