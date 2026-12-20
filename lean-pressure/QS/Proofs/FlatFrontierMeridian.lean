module

public import QS.Proofs.FlatFrontierProductChart
public import QS.Defs.AngularAction
import QS.Proofs.ZeroJoinTorus
import QS.Proofs.PropagateFlow
import Mathlib.Analysis.ODE.ExistUnique

/-! Lane M319, B4.5 §1 "Product chart": the meridian `γ₀` of the join by arclength in a fixed
half-plane (`exists_meridian`), from a torus chart `Y` of the join on which the rotations are
the translations by `v (N, M)`, `(M, N)` coprime. -/

public section

namespace QS.FlatFrontierChart

open Set Filter Topology
open scoped ContDiff

/-- On a set `S ⊆ V` kept by the action, where its generator is the rotation field, the action
is the rotation (uniqueness for `x' = R x`; as `ZeroJoinTorus.flow_eq_rotatePoint_on_leaf`,
with the invariance of `S` given). -/
theorem flow_eq_rotatePoint_of_mem {V S : Set E3} {Φ : ℝ → E3 → E3} {K : E3 → E3} {o e : E3}
    (act : IsFreeCircleAction V Φ K) (he : ‖e‖ = 1) (hSV : S ⊆ V)
    (hK : EqOn K (rotationField o e) S) (hmem : ∀ x ∈ S, ∀ v : ℝ, Φ v x ∈ S) :
    ∀ x ∈ S, ∀ v : ℝ, Φ v x = rotatePoint o e v x := by
  intro x hx
  have := ODE_solution_unique_univ (v := fun _ => rotationField o e) (s := fun _ => Set.univ)
    (K := ‖crossLeftCLM e‖₊) (t₀ := 0) (f := fun w => Φ w x) (g := fun w => rotatePoint o e w x)
    (fun _ => (lipschitzWith_rotationField o e).lipschitzOnWith)
    (fun t => ⟨by rw [← hK (hmem x hx t)]; exact act.velocity x (hSV hx) t, trivial⟩)
    (fun t => ⟨hasDerivAt_rotatePoint he x t, trivial⟩)
    (by simp only [act.zero x (hSV hx), rotatePoint_zero])
  exact fun v => congrFun this v

/-- **The meridian** of a torus `S = Y(ℝ²)` on which the rotations about the axis `(o, e)` are
the translations by `v (N, M)`, `(M, N)` coprime, and which avoids the axis: a smooth curve by
arclength in a half-plane through the axis, whose rotations cover `S` with fibers
`(L ℤ) × (2π ℤ)` (M280 proofs/B4.5 §1, "Product chart": `γ₀ : ℝ/Lℤ → S₀ ∩ Π₀`). -/
theorem exists_meridian {o e : E3} (he : ‖e‖ = 1) {S : Set E3} {Y : ℝ × ℝ → E3}
    (hY : ContDiff ℝ ∞ Y) (hrange : Set.range Y = S)
    (hfib : ∀ u v : ℝ × ℝ, Y u = Y v ↔ SameAngle u.1 v.1 ∧ SameAngle u.2 v.2)
    (himm : ∀ u : ℝ × ℝ, Function.Injective (fderiv ℝ Y u))
    {M N : ℤ} (hcop : Nat.Coprime M.natAbs N.natAbs)
    (hrot : ∀ u : ℝ × ℝ, ∀ v : ℝ, rotatePoint o e v (Y u) = Y (u + v • ((N : ℝ), (M : ℝ))))
    (haxis : ∀ x ∈ S, rotationField o e x ≠ 0) :
    ∃ (γ : ℝ → E3) (L : ℝ) (a : E3), IsMeridian o e S γ L a := sorry

end QS.FlatFrontierChart

end
