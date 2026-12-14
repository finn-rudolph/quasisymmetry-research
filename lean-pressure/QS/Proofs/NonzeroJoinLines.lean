module

public import QS.Defs.AngularAction
public import QS.Defs.MagneticTime

/-! Magnetic lines meet `K` orbits on a leaf of nonzero phase speed, for companion 33
(`statements/NonzeroPairingJoin.md`, S6 line 619, Q5 §5c.4). No strength variation is used:
only the joint chart of the leaf and the orbit clause of the action. -/

public section

namespace QS

namespace NonzeroJoin

/-- On a leaf with `a ≠ 0`, the magnetic line through any point meets the `K` orbit of any other
point at a finite magnetic time. In the joint chart `B/F` is a constant vector `β` and the orbit
direction is `k = ε(N, M)`; `a ≠ 0` makes `β` and `k` independent, so the two straight lines in
angle space meet, and the line of `B/F` is a reparametrized magnetic trajectory. -/
theorem lines_meet_orbits {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (band : IsRegularBand V B p s I) (angles : HasAngularLeaves V B s I)
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ}
    (act : IsRegularAngularAction V B s I Φ K Ψ A a) {t : ℝ} (ht : t ∈ I) (ha : a t ≠ 0)
    {y z : E3} (hy : y ∈ leaf V s t) (hz : z ∈ leaf V s t) :
    ∃ (J : Set ℝ) (γ : ℝ → E3) (τ₁ w : ℝ), IsMagneticTrajectory V B J γ ∧ 0 ∈ J ∧ τ₁ ∈ J ∧
      γ 0 = y ∧ γ τ₁ = Φ w z := sorry

end NonzeroJoin

end QS
