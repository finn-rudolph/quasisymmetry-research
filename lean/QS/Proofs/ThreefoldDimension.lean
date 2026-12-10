module

public import QS.Statements.ThreefoldDimension
import QS.Lib.PositionTangentBound
import QS.Proofs.NineRowsGenericFibre
import QS.Proofs.VelocityBoundary
import Mathlib.SetTheory.Cardinal.Basic

namespace QS

open TStar

/-- X88 §5, equality case of the tangent bound. A two-dimensional fibre dense
in its affine tangent plane would supply a line at velocity infinity. -/
theorem no_fourfold_over_position_surface (hv : VelocityBoundary)
    (k : Constants ℂ) (hk : k.dl * k.hF ≠ 0) (I : Ideal ChartRing) [I.IsPrime]
    (hs : IsDStable k I) (ht : ¬ ConstMod I (coord .t)) (hr : nineRowIdeal k ≤ I)
    (hb : Algebra.trdeg ℂ (positionField I) = 2) : trdegMod I ≠ 4 := sorry

private theorem lt_four_of_surface_bound (k : Constants ℂ) (hk : k.dl * k.hF ≠ 0)
    (I : Ideal ChartRing) [I.IsPrime] (hs : IsDStable k I) (ht : ¬ ConstMod I (coord .t))
    (hr : nineRowIdeal k ≤ I) (hb : Algebra.trdeg ℂ (positionField I) = 2) : trdegMod I < 4 := by
  apply lt_of_le_of_ne _ (no_fourfold_over_position_surface VelocityBoundary.proof k hk I hs ht hr hb)
  have h := trdegMod_le_twice_position_of_nineRows k I hs hr
  rw [hb, ← Nat.cast_ofNat (R := Cardinal), ← Nat.cast_mul] at h
  exact h

public theorem ThreefoldDimension.proof : ThreefoldDimension := by
  intro k hk I hI hs ht
  constructor
  · intro hr
    exact ⟨trdegMod_le_twice_position_of_nineRows k I hs hr, lt_four_of_surface_bound k hk I hs ht hr⟩
  · intro hJ
    obtain ⟨_, ⟨p, hp, hp0, hpr⟩, hrJ⟩ := NineRowsGenericFibre.proof k hk
    have hr := hrJ.trans hJ
    have hnd : ¬ DominatesPositions I := fun h => hp0 (h p hp (hr hpr))
    refine ⟨?_, fun h => (hnd h).elim⟩
    have hb := trdeg_positionField_le_two_of_not_dominant I hnd
    apply (Cardinal.lt_natCast_add_one_iff (n := 3)).mp
    rw [← Nat.cast_succ]
    rcases hb.lt_or_eq with hb | hb
    · have h1 : Algebra.trdeg ℂ (positionField I) ≤ 1 :=
        (Cardinal.lt_natCast_add_one_iff (n := 1)).mp (by rwa [← Nat.cast_succ])
      have h2 := (trdegMod_le_twice_position_of_nineRows k I hs hr).trans (mul_le_mul_right h1 2)
      rw [mul_one] at h2
      exact h2.trans_lt (by norm_cast)
    · exact lt_four_of_surface_bound k hk I hs ht hr hb

end QS
