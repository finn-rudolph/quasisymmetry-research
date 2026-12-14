module

import QS.Proofs.PropagateCore
import QS.Proofs.PropagateFlat
import QS.Proofs.PropagateRotation
import QS.Statements.AngularRigidity

/-! Interfaces of the helpers of companion 35 (M235). Paper results are explicit inputs. -/

namespace QS

-- Agreement on the leaves of one side supplies the flat input of 34 at a zero of A.
example (zeroJoin : ZeroPairingJoin)
    (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (band : IsRegularBand V B p s I) (angles : HasAngularLeaves V B s I)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ)
    (act : IsRegularAngularAction V B s I Φ K Ψ A a)
    (o e : E3) (unit : ‖e‖ = 1) (c t : ℝ) (ht : t ∈ I) (hct : c < t) (hA : A t = 0)
    (side : MatchesRotationOn V s (Set.Ioo c t) K o e) :
    ∃ E : Set ℝ, IsBandInterval I E ∧ t ∈ E ∧ MatchesRotationOn V s E K o e :=
  zeroJoin V B p s I band angles Φ K Ψ A a act o e unit I band.isBandInterval_self t ht hA
    (matchesRotationToAllOrders_of_below band.label.isOpen band.label.smooth band.label.regular
      act.action.generator_smooth hct side)

-- For 41: with the core data, a tube of agreement around the axis gives the conclusion of 41
-- for the circle's own normal, with no separate condition at the axis.
example (propagate : PropagateRotation)
    (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (fill : IsAngularFilling U Γ B p s I)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ)
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    (o e : E3) (r : ℝ) (circle : IsAxisCircle Γ o e r)
    (W : Set E3) (hW : IsOpen W) (inc : Γ ⊆ W) (tube : Set.EqOn K (rotationField o e) W) :
    ∃ (o e : E3) (r : ℝ), IsAxisCircle Γ o e r ∧ IsRotationSymmetry U Γ B s I o e :=
  ⟨o, e, r, circle, (eqOn_and_symmetry_of_tube propagate fill core circle.1 hW inc tube).2⟩

-- The implication itself takes both joins as inputs.
example (nonzeroJoin : NonzeroPairingJoin) (zeroJoin : ZeroPairingJoin) : PropagateRotation :=
  propagateRotation_of_joins nonzeroJoin zeroJoin

end QS
