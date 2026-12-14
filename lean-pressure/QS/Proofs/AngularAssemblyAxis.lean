module

public import QS.Defs.CoreAction
public import QS.Defs.RotationMatch
import QS.Proofs.PropagateFlow
import QS.Lib.FrenetCross
import Mathlib.Analysis.ODE.ExistUnique

/-! The axis part of 41 (`statements/AngularRigidity.md`) and the union with the
regular band. Only the core clauses of `HasCoreData` enter: the orbit of the core,
the generator `K = (A₀/F₀) B` on `Γ`, and the action's velocity and identity.
Together with `K = R` on `Γ` (the circle conclusion of 40) the action on `Γ` is the
rotation (ODE uniqueness along the orbit), so every rotation preserves `Γ` and,
since `B` is a constant multiple of `K = R` there, carries `B` on `Γ` equivariantly.
`symmetry_union` joins this with the band symmetry `IsRotationSymmetry (U \ Γ) ∅`
of 35. -/

public section

namespace QS

namespace AngularAssembly

open Set

/-- The rotation about `e` commutes with the cross product by `e`, for any `e`. -/
theorem rotateVector_cross (e y : E3) (v : ℝ) :
    rotateVector e v (cross e y) = cross e (rotateVector e v y) := by
  simp only [rotateVector, cross_add_right', cross_smul_right', cross_self_eq_zero,
    inner_cross_self_left, mul_zero, zero_smul, smul_zero, add_zero]

/-- The rotation is linear. -/
theorem rotateVector_smul (e y : E3) (v c : ℝ) :
    rotateVector e v (c • y) = c • rotateVector e v y := by
  rw [← rotateCLM_apply, ← rotateCLM_apply, map_smul]

/-- The rotation field is equivariant under its own rotations. -/
theorem rotationField_rotatePoint (o e x : E3) (v : ℝ) :
    rotationField o e (rotatePoint o e v x) = rotateVector e v (rotationField o e x) := by
  rw [rotationField, rotationField, rotatePoint, add_sub_cancel_left, rotateVector_cross]

/-- On an invariant set where the generator is the unit rotation field, the flow is the
rotation. No openness is needed: both curves solve the same Lipschitz equation. -/
theorem flow_eq_rotatePoint_on {S : Set E3} {Φ : ℝ → E3 → E3} {K : E3 → E3} {o e : E3}
    (he : ‖e‖ = 1) (vel : ∀ x ∈ S, ∀ v : ℝ, HasDerivAt (fun w => Φ w x) (K (Φ v x)) v)
    (zero : ∀ x ∈ S, Φ 0 x = x) (mem : ∀ x ∈ S, ∀ v : ℝ, Φ v x ∈ S)
    (hK : Set.EqOn K (rotationField o e) S) :
    ∀ x ∈ S, ∀ v, Φ v x = rotatePoint o e v x := by
  intro x hx
  have := ODE_solution_unique_univ (v := fun _ => rotationField o e) (s := fun _ => Set.univ)
    (K := ‖crossLeftCLM e‖₊) (t₀ := 0) (f := fun w => Φ w x) (g := fun w => rotatePoint o e w x)
    (fun _ => (lipschitzWith_rotationField o e).lipschitzOnWith)
    (fun t => ⟨by rw [← hK (mem x hx t)]; exact vel x hx t, trivial⟩)
    (fun t => ⟨hasDerivAt_rotatePoint he x t, trivial⟩)
    (by simp only [zero x hx, rotatePoint_zero])
  exact fun v => congrFun this v

/-- If the action on the core orbit is the rotation, every rotation preserves the core. -/
theorem image_axis {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {F₀ A₀ Ψ₀ : ℝ}
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀) (sub : Γ ⊆ U) {o e : E3}
    (flow : ∀ x ∈ Γ, ∀ v, Φ v x = rotatePoint o e v x) (v : ℝ) :
    rotatePoint o e v '' Γ = Γ := by
  have mem : ∀ x ∈ Γ, ∀ w, Φ w x ∈ Γ := fun x hx w => core.orbit x hx ▸ ⟨w, rfl⟩
  apply Set.Subset.antisymm
  · rintro _ ⟨x, hx, rfl⟩
    rw [← flow x hx v]
    exact mem x hx v
  · intro y hy
    refine ⟨Φ (-v) y, mem y hy (-v), ?_⟩
    rw [← flow _ (mem y hy (-v)) v, ← core.extended.action.add y (sub hy),
      add_neg_cancel, core.extended.action.zero y (sub hy)]

/-- The axis part of 41 from the core clauses and `K = R` on `Γ` alone: every rotation
preserves `Γ` and carries `B` on `Γ` equivariantly. -/
theorem axis_symmetry {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {F₀ A₀ Ψ₀ : ℝ}
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀) (sub : Γ ⊆ U) {o e : E3}
    (he : ‖e‖ = 1) (hK : Set.EqOn K (rotationField o e) Γ) (v : ℝ) :
    rotatePoint o e v '' Γ = Γ ∧
      ∀ x ∈ Γ, B (rotatePoint o e v x) = rotateVector e v (B x) := by
  have mem : ∀ x ∈ Γ, ∀ w, Φ w x ∈ Γ := fun x hx w => core.orbit x hx ▸ ⟨w, rfl⟩
  have flow := flow_eq_rotatePoint_on he
    (fun x hx => core.extended.action.velocity x (sub hx))
    (fun x hx => core.extended.action.zero x (sub hx)) mem hK
  have image := image_axis core sub flow v
  refine ⟨image, fun x hx => ?_⟩
  -- On the core `K = c • B` with `c = A₀ / F₀ ≠ 0`, since `K ≠ 0` there.
  have hc : A₀ / F₀ ≠ 0 := by
    intro h0
    apply core.extended.action.nonzero x (sub hx)
    rw [core.generator x hx, h0, zero_smul]
  have hB : ∀ y ∈ Γ, B y = (A₀ / F₀)⁻¹ • rotationField o e y := fun y hy => by
    rw [← hK hy, core.generator y hy, smul_smul, inv_mul_cancel₀ hc, one_smul]
  have hT : rotatePoint o e v x ∈ Γ := image ▸ Set.mem_image_of_mem _ hx
  rw [hB _ hT, hB x hx, rotateVector_smul, rotationField_rotatePoint]

/-- The union of the band symmetry of 35 with the axis symmetry is the symmetry of 41. -/
theorem symmetry_union {U Γ : Set E3} {B : E3 → E3} {s : E3 → ℝ} {I : Set ℝ} {o e : E3}
    (sub : Γ ⊆ U) (band : IsRotationSymmetry (U \ Γ) ∅ B s I o e)
    (axis : ∀ v : ℝ, rotatePoint o e v '' Γ = Γ ∧
      ∀ x ∈ Γ, B (rotatePoint o e v x) = rotateVector e v (B x)) :
    IsRotationSymmetry U Γ B s I o e := by
  intro v
  obtain ⟨domain, field, levels⟩ := band v
  rw [Set.sdiff_empty] at levels
  refine ⟨?_, ?_, levels⟩
  · rw [← Set.sdiff_union_of_subset sub, Set.image_union, domain, (axis v).1]
  · intro x hx
    by_cases hΓ : x ∈ Γ
    · exact (axis v).2 x hΓ
    · exact field x ⟨hx, hΓ⟩

end AngularAssembly

end QS
