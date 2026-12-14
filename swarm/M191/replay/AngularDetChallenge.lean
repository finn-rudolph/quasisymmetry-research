module

public import QS.Lib.AngularDetDefs
public import Mathlib.Algebra.Order.Ring.Defs
public import Mathlib.RingTheory.PowerSeries.Basic
public import Mathlib.Basic.Real.Basic

/-!
M191 comparator challenge (temporary: copied to `lean-pressure/QS/Tests/AngularDetChallenge.lean` only for the
replay, never committed there). States the three public results of `QS/Lib/AngularDetKrylov.lean` with `sorry`.
-/

public section

namespace QS.AngularDet

theorem firstFactor_firstRow {R : Type*} [CommRing R] (β a B J f S m : R) :
    (shiftedKrylov (fastBlock β a B J) (firstRow β a B J f S m) 3).det =
      -(256 * B ^ 6 * fastDelta β a B J ^ 5 * (β * B * f ^ 2 * S ^ 2 - J * m ^ 2) ^ 2) := sorry

theorem det_shiftedKrylov_ne_zero {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    {β a B J x z : K} (hB : B < 0) (hβJ : 0 < β * J) (hxz : x ≠ 0 ∨ z ≠ 0) (s : ℕ) :
    (shiftedKrylov (fastBlock β a B J) (duRow x z) s).det ≠ 0 := sorry

theorem firstFactor_firstRow_eq_zero_iff {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    {β a B J f S m : K} (hB : B < 0) (hβJ : 0 < β * J) (hf : f ≠ 0) :
    (shiftedKrylov (fastBlock β a B J) (firstRow β a B J f S m) 3).det = 0 ↔ S = 0 ∧ m = 0 := sorry

open PowerSeries in
theorem firstFactor_order {β a B J f S' m' : ℝ⟦X⟧} (n : ℕ)
    (hB : constantCoeff B < 0) (hβJ : 0 < constantCoeff β * constantCoeff J) (hf : constantCoeff f ≠ 0)
    (h0 : constantCoeff S' ≠ 0 ∨ constantCoeff m' ≠ 0) :
    ∃ u : ℝ⟦X⟧, (shiftedKrylov (fastBlock β a B J) (firstRow β a B J f (X ^ n * S') (X ^ n * m')) 3).det =
      X ^ (4 * n) * u ∧ constantCoeff u ≠ 0 := sorry

end QS.AngularDet
