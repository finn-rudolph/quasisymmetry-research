module

import QS.Statements.ClosedFrenetCircle
import QS.Defs.AngularAction

/-! Interface checks for 08. The paper statement is an explicit input.
The rotation application starts afresh with the set equality for a circle. -/

namespace QS

-- The rank arguments supply constant Frenet data on the actual arclength orbit.
example (close : ClosedFrenetCircle) (Γ : Set E3) (γ : ℝ → E3) (P k τ : ℝ)
    (orbit : IsClosedCurve γ P) (range_eq : Set.range γ = Γ)
    (regularity : ContDiff ℝ 3 γ) (speed : ∀ s, ‖deriv γ s‖ = 1)
    (pos : 0 < k) (curvature : ∀ s, Frenet.curvature γ s = k)
    (torsion : ∀ s, Frenet.torsion γ s = τ) :
    τ = 0 ∧ P = 2 * Real.pi / k ∧ ∃ o e, IsAxisCircle Γ o e k⁻¹ := by
  obtain ⟨ht, ⟨o, e, circle, _⟩, once⟩ := close.1 γ P k τ
    ⟨orbit.period_pos, orbit.periodic, regularity, speed, pos, curvature, torsion⟩
  exact ⟨ht, (once orbit.injOn).1, o, e, range_eq ▸ circle⟩

-- For 36, apply the corollary to the generator's own primitive parametrization.
example (close : ClosedFrenetCircle) (U Γ : Set E3) (o e : E3) (r c : ℝ)
    (circle : IsAxisCircle Γ o e r) (Φ : ℝ → E3 → E3) (K : E3 → E3)
    (action : IsFreeCircleAction U Φ K) (x : E3) (hx : x ∈ U)
    (orbit : IsClosedCurve (fun v => Φ v x) (2 * Real.pi))
    (range_eq : Set.range (fun v => Φ v x) = Γ)
    (speed : ∀ y ∈ Γ, ‖K y‖ = c) :
    c = r ∧ ∃! n : E3, (n = e ∨ n = -e) ∧ ∀ y ∈ Γ, K y = cross n (y - o) := by
  refine close.2 Γ o e r circle K (fun v => Φ v x) c
    ⟨orbit, range_eq, fun v => (action.velocity x hx v).deriv, ?_⟩
  intro v
  rw [(action.velocity x hx v).deriv]
  exact speed _ (range_eq ▸ Set.mem_range_self v)

end QS
