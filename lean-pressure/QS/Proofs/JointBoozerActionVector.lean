module

public import QS.Proofs.JointBoozerPhase
public import QS.Proofs.JointBoozerCompose
public import QS.Proofs.JointBoozerFamily

/-! Lane M196. The action vector of a primitive representation, toward companion 02
(`statements/RegularAngularAction.md`, "Angular description and orientation").

For a primitive representation `(X, M, N, b)` of a compact regular leaf, the tangent vector
`DX(u)(N, M)` at `X u` depends only on the point (`fderiv_eq_of_eq`). Up to one sign for the whole
leaf, it does not depend on the representation (`actionVector_change`). The proof combines
`leaf_change`, `phase_change_pair`, `phase_unique` and the identity `L (N', M') = det L · (N, M)`
for the transformed pair. -/

@[expose] public section

namespace QS.JointBoozer

variable {V : Set E3} {B : E3 → E3} {s : E3 → ℝ} {t : ℝ}

/-- The differential of a joint chart at `u` depends only on the point `X u`. -/
theorem fderiv_eq_of_eq (hF : FrameHyp V B s) {X : ℝ × ℝ → E3}
    (hX : IsJointChart (leaf V s t) B s X) {u u' : ℝ × ℝ} (h : X u = X u') (w : ℝ × ℝ) :
    fderiv ℝ X u w = fderiv ℝ X u' w := by
  rw [chart_fderiv hF hX (chart_rows hX).1 (chart_rows hX).2,
    chart_fderiv hF hX (chart_rows hX).1 (chart_rows hX).2, h]

/-- The action vector `DX(u)(N, M)` of a primitive representation is independent of the
representation up to one sign on the leaf. -/
theorem actionVector_change (hF : FrameHyp V B s) (hcpt : IsCompact (leaf V s t))
    {X Y : ℝ × ℝ → E3} {M N M' N' : ℤ} {b b' : ℝ → ℝ}
    (hX : IsPrimitiveRepresentation (leaf V s t) B s X M N b)
    (hY : IsPrimitiveRepresentation (leaf V s t) B s Y M' N' b') :
    ∃ ε : ℝ, (ε = 1 ∨ ε = -1) ∧ ∀ u v : ℝ × ℝ, X u = Y v →
      fderiv ℝ Y v ((N' : ℝ), (M' : ℝ)) = ε • fderiv ℝ X u ((N : ℝ), (M : ℝ)) := by
  obtain ⟨L, hL, d, hYd⟩ := leaf_change hF hcpt hX.1 hY.1
  have hpm := phase_unique (phase_change_pair hX.2 hL hYd) hY.2
  have hdet : L.det = L 0 0 * L 1 1 - L 0 1 * L 1 0 := Matrix.det_fin_two L
  -- the sign: `σ = ±1` from the phase, times `det L = ±1`
  obtain ⟨σ, hσ, hM', hN'⟩ : ∃ σ : ℤ, (σ = 1 ∨ σ = -1) ∧
      M' = σ * (M * L 0 0 - N * L 1 0) ∧ N' = σ * (N * L 1 1 - M * L 0 1) := by
    rcases hpm with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · exact ⟨1, Or.inl rfl, by rw [h1]; ring, by rw [h2]; ring⟩
    · exact ⟨-1, Or.inr rfl, by rw [h1]; ring, by rw [h2]; ring⟩
  have hLu : L.det = 1 ∨ L.det = -1 := Int.isUnit_iff.1 hL
  refine ⟨((σ * L.det : ℤ) : ℝ), ?_, fun u v huv => ?_⟩
  · rcases hσ with rfl | rfl <;> rcases hLu with h | h <;> rw [h] <;> norm_num
  have hYfun : Y = fun u => X (changeAngles L d u) := funext hYd
  have hXd := chart_differentiable hX.1
  rw [hYfun, fderiv_comp_changeAngles hXd L d v,
    fderiv_eq_of_eq hF hX.1 (show X (changeAngles L d v) = X u by rw [← hYd, huv]), ← map_smul]
  congr 1
  rw [hM', hN', hdet]
  ext <;> simp <;> ring

end QS.JointBoozer
