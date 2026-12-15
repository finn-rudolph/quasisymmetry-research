module

public import QS.Defs.CoreAction
public import QS.Defs.CoreRotation
public import QS.Defs.NormalJets

/-! Transport of the binormal test around the core (lane M255).

X154/continuation, statement: "It is enough to check (1) at one core point because
`[R, B] = [R - K, B]` vanishes to infinite order along the core, so the first jet of `B` there is
transported by rotations." Here `e · H_x e` is shown to be the same at all core points. -/

public section

namespace QS.CoreTrace

open Set Filter Topology
open scoped ContDiff

/-- The binormal entry `e · H_x e` of the primitive Hessian is the same at every core point. -/
theorem entry_eq {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {F₀ A₀ Ψ₀ : ℝ}
    (hF : IsAngularFilling U Γ B p s I) (hC : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    {o e : E3} {r : ℝ} (hcirc : IsAxisCircle Γ o e r) (hmatch : MatchesRotationToAllOrders Γ K o e)
    {x y : E3} (hx : x ∈ Γ) (hy : y ∈ Γ) :
    inner ℝ e (primitiveHessian Ψ y e) = inner ℝ e (primitiveHessian Ψ x e) := sorry

/-- A nonzero binormal entry at one core point is nonzero at every core point. -/
theorem entry_ne_zero {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {F₀ A₀ Ψ₀ : ℝ}
    (hF : IsAngularFilling U Γ B p s I) (hC : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    {o e : E3} {r : ℝ} (hcirc : IsAxisCircle Γ o e r) (hmatch : MatchesRotationToAllOrders Γ K o e)
    {x₀ : E3} (hx₀ : x₀ ∈ Γ) (htest : inner ℝ e (primitiveHessian Ψ x₀ e) ≠ 0)
    {x : E3} (hx : x ∈ Γ) : inner ℝ e (primitiveHessian Ψ x e) ≠ 0 := by
  rw [entry_eq hF hC hcirc hmatch hx₀ hx]
  exact htest

end QS.CoreTrace
