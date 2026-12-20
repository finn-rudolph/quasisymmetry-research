module

public import QS.Proofs.UnitShellField
import Mathlib.Analysis.SpecialFunctions.Sqrt

/-! Lane M314. The leaves, the label and the reference chart of a `UnitShell` in space. -/

@[expose] public section

namespace QS.UnitShell

open FillingExample RotationExample
open scoped ContDiff

variable {S : UnitShell}

theorem lift_rot (y : ℝ × ℝ) (φ v : ℝ) :
    rotatePoint 0 north v (lift y φ) = lift y (φ + v) := sorry

theorem merid_lift {y : ℝ × ℝ} (hy : 0 ≤ y.1) (φ : ℝ) : merid (lift y φ) = y := sorry

theorem Valid.χ_mem (hS : S.Valid) {u : ℝ × ℝ × ℝ} (hu : u.1 ∈ S.J) : S.χ u ∈ S.V := sorry

theorem Valid.Ψ_χ (hS : S.Valid) {u : ℝ × ℝ × ℝ} (hu : u.1 ∈ S.J) : S.Ψ (S.χ u) = u.1 := sorry

theorem Valid.exists_χ (hS : S.Valid) {x : E3} (hx : x ∈ S.V) :
    ∃ u : ℝ × ℝ × ℝ, u.1 ∈ S.J ∧ S.χ u = x := sorry

theorem Valid.image_Ψ (hS : S.Valid) : S.Ψ '' S.V = S.J := sorry

theorem Valid.leaf_eq (hS : S.Valid) {t : ℝ} (ht : t ∈ S.J) :
    leaf S.V S.Ψ t = Set.range (fun u : ℝ × ℝ => S.χ (t, u)) := sorry

theorem Valid.label (hS : S.Valid) : IsRegularLabel S.V S.B S.pres S.Ψ S.J := sorry

/-- The flux is invariant, so it is its own rotation mean. -/
theorem mean_eq : actionMean (rotatePoint 0 north) S.Ψ = S.Ψ := sorry

theorem Valid.contDiffAt_χ (hS : S.Valid) {u : ℝ × ℝ × ℝ} (hu : u.1 ∈ S.J) :
    ContDiffAt ℝ ∞ S.χ u := sorry

theorem Valid.bijective_χ (hS : S.Valid) {u : ℝ × ℝ × ℝ} (hu : u.1 ∈ S.J) :
    Function.Bijective (fderiv ℝ S.χ u) := sorry

theorem Valid.gradient_ne (hS : S.Valid) {x : E3} (hx : x ∈ S.V) : gradient S.Ψ x ≠ 0 := sorry

theorem Valid.flow_χ (hS : S.Valid) {u : ℝ × ℝ × ℝ} (hu : u.1 ∈ S.J) :
    fderiv ℝ S.χ u (1, 0, 0) =
      (‖gradient S.Ψ (S.χ u)‖ ^ 2)⁻¹ • gradient S.Ψ (S.χ u) := sorry

theorem Valid.fibers_χ (hS : S.Valid) {u v : ℝ × ℝ × ℝ} (hu : u.1 ∈ S.J) (hv : v.1 ∈ S.J) :
    S.χ u = S.χ v ↔
      u.1 = v.1 ∧ (∃ i : ℤ, u.2.1 - v.2.1 = (i : ℝ) * S.L) ∧ SameAngle u.2.2 v.2.2 := sorry

theorem χ_rotation (r m φ : ℝ) : S.χ (r, m, φ) = rotatePoint 0 north φ (S.χ (r, m, 0)) := sorry

theorem Valid.meridian_χ (hS : S.Valid) : ∃ a : E3, ‖a‖ = 1 ∧ inner ℝ a north = 0 ∧
    ∀ m : ℝ, ‖deriv (fun z => S.χ (0, z, 0)) m‖ = 1 ∧
      ∃ r z : ℝ, 0 < r ∧ S.χ (0, m, 0) = 0 + r • a + z • north := sorry

end QS.UnitShell
