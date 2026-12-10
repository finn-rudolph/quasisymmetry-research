module

public import QS.Statements.ThreefoldDominance
import QS.Lib.PositionTangentBound
import QS.Proofs.VelocityBoundary
import Mathlib.SetTheory.Cardinal.Basic

namespace QS

open TStar

/-- M148 §§2–6 and M160 §3. Exclusion of a curve fibre over a position surface. -/
theorem no_threefold_over_position_surface (hv : VelocityBoundary)
    (k : Constants ℂ) (hk : k.dl * k.hF ≠ 0) (I : Ideal ChartRing) [I.IsPrime]
    (hs : IsDStable k I) (hr : nineRowIdeal k ≤ I) (ht : ¬ ConstMod I (coord .t))
    (hb : Algebra.trdeg ℂ (positionField I) = 2) : trdegMod I ≠ 3 := sorry

public theorem ThreefoldDominance.proof : ThreefoldDominance := by
  intro k hk I hI hs hr ht h3
  by_contra hn
  have hb := trdeg_positionField_le_two_of_not_dominant I hn
  apply no_threefold_over_position_surface VelocityBoundary.proof k hk I hs hr ht _ h3
  apply le_antisymm hb
  by_contra! hlt
  have h1 : Algebra.trdeg ℂ (positionField I) ≤ 1 :=
    (Cardinal.lt_natCast_add_one_iff (n := 1)).mp (by rwa [← Nat.cast_succ])
  have h2 := (trdegMod_le_twice_position_of_nineRows k I hs hr).trans (mul_le_mul_right h1 2)
  rw [h3, mul_one] at h2
  exact (by norm_num : ¬ (3 : Cardinal) ≤ 2) h2

end QS
