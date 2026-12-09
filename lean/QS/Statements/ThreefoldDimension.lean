module

public import QS.Defs.TStarGradings

@[expose] public section

namespace QS

open TStar

/-- Graph bd5c8b3e, X88 §§4–5 and M160 REVIEW 5. With nonconstant t, nine rows give
dim S ≤ 2 dim B and exclude a fourfold over a position surface. For the fixed-profile
system dim S ≤ 3, and in the dominant case the field degree is at most 23 (21 at ω_F=4). -/
def ThreefoldDimension : Prop :=
  ∀ k : Constants ℂ, k.dl * k.hF ≠ 0 →
    ∀ (I : Ideal ChartRing) [I.IsPrime], IsDStable k I → ¬ ConstMod I (coord .t) →
      let B := positionField I
      let dimB := Algebra.trdeg ℂ B
      (nineRowIdeal k ≤ I → trdegMod I ≤ 2 * dimB ∧ (dimB = 2 → trdegMod I < 4)) ∧
      (J k ≤ I → trdegMod I ≤ 3 ∧ (DominatesPositions I →
        Module.rank B (FractionRing (ChartRing ⧸ I)) ≤ if k.omF = 4 then 21 else 23))

end QS
