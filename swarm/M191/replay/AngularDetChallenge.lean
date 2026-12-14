module

public import QS.Lib.AngularDetDefs
public import Mathlib.Algebra.Order.Ring.Defs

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

end QS.AngularDet
