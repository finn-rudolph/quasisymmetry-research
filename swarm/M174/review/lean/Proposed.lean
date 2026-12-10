module

public import QS.Defs.Places

/-! Referee's proposals (M174 review): typecheck only. -/

@[expose] public section

namespace QS

open TStar

/-- Proposed witness for `QS.PlaceCurve`: a moving `D`-stable prime of transcendence degree 1,
with a place of its function field. Expected at all fourteen constants zero, with the ideal of the
scaling orbit (t, c, d, a, u, v, η) = (-1/(4λ²), -λ/2, -λ/2, 0, λ, λ, 0) below. -/
def PlaceCurve_witness : Prop :=
  ∃ (k : Constants ℂ) (I : Ideal ChartRing), I.IsPrime ∧ IsDStable k I ∧ Moving k I ∧
    trdegMod I = 1 ∧ ∃ ν : AddValuation (FunctionField I) (WithTop ℤ), IsPlace ν

/-- The explicit form. -/
def PlaceCurve_witness_explicit : Prop :=
  let k : Constants ℂ := ⟨0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0⟩
  let I : Ideal ChartRing := Ideal.span {coord .a, coord .eta, coord .c - coord .d,
    coord .u - coord .v, 2 * coord .c + coord .u, 4 * coord .t * coord .u ^ 2 + 1}
  I.IsPrime ∧ IsDStable k I ∧ Moving k I ∧ trdegMod I = 1 ∧
    ∃ ν : AddValuation (FunctionField I) (WithTop ℤ), IsPlace ν

/-- Proposed strengthening of `QS.PlaceLemma_witness_regular`: the regular place is also tangent
(Lemma 0 (e) with `D' = δ`, `s = 0`). -/
def PlaceLemma_witness_regular' : Prop :=
  ∃ k : Constants ℂ,
    (⊥ : Ideal ChartRing).IsPrime ∧ IsDStable k ⊥ ∧
    ∃ δ : Derivation ℂ (FunctionField ⊥) (FunctionField ⊥), IsInduced k ⊥ δ ∧
      (∃ f : FunctionField ⊥, δ f ≠ 0) ∧
      ∃ ν : AddValuation (FunctionField ⊥) (WithTop ℤ), IsPlace ν ∧ IsDRegular ν δ ∧
        (∃ τ : FunctionField ⊥, 0 < ν τ ∧ ν τ ≠ ⊤) ∧
        ∃ g : FunctionField ⊥, 0 ≤ ν g ∧ ν (δ g) = 0

/-- Proposed cell (ii) of `QS.CurvePoleCells`, the branch `x → 0`, dilation-correct:
`X = 2 h_F L` (M158's `X = 2L` is at `h_F = 1`). -/
def cellIIx (k : Constants ℂ) (I : Ideal ChartRing) (ν : AddValuation (FunctionField I) (WithTop ℤ)) :
    Prop :=
  let val : ChartRing → WithTop ℤ := fun f => ν (toFF I f)
  let t : ChartRing := coord .t
  let x : ChartRing := xMean k
  let l : ChartRing := ell k
  2 • val x = val t ∧ val t < 2 • val (x - algebraMap ℂ ChartRing (2 * k.hF) * t * l)

end QS
