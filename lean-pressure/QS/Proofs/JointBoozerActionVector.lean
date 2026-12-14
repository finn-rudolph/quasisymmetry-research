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
for the transformed pair. `angular_description_transfer` moves a whole angular description
(`K(X u) = DX(u) k`, `Φ_v(X u) = X(u + v k)`, `k = ε (N, M)`) from one primitive representation of
the leaf to any other one, as needed for 02 and its witness. -/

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

/-- Linear part of an affine change of angles. -/
theorem changeAngles_add (L : Matrix (Fin 2) (Fin 2) ℤ) (d u w : ℝ × ℝ) :
    changeAngles L d (u + w) = changeAngles L d u +
      ((L 0 0 : ℝ) * w.1 + L 0 1 * w.2, (L 1 0 : ℝ) * w.1 + L 1 1 * w.2) := by
  simp only [changeAngles, Prod.fst_add, Prod.snd_add, Prod.mk_add_mk]
  ext <;> simp only <;> ring

/-- Translating two angle points with the same image by the same vector keeps the images
equal. -/
theorem chart_eq_add {S : Set E3} {X : ℝ × ℝ → E3} (hX : IsJointChart S B s X) {u u' : ℝ × ℝ}
    (h : X u = X u') (w : ℝ × ℝ) : X (u + w) = X (u' + w) := by
  rw [hX.fibers] at h ⊢
  obtain ⟨⟨k₁, hk₁⟩, ⟨k₂, hk₂⟩⟩ := h
  exact ⟨⟨k₁, by simp only [Prod.fst_add]; linarith⟩, ⟨k₂, by simp only [Prod.snd_add]; linarith⟩⟩

/-- The angular description of an action (generator `K = DX(u) k` and orbits
`Φ_v(X u) = X(u + v k)` with `k = ε (N, M)`) transfers from one primitive representation of a
compact regular leaf to every other one, with a new sign. -/
theorem angular_description_transfer (hF : FrameHyp V B s) (hcpt : IsCompact (leaf V s t))
    {X₀ X : ℝ × ℝ → E3} {M₀ N₀ M N : ℤ} {b₀ b : ℝ → ℝ}
    (hX₀ : IsPrimitiveRepresentation (leaf V s t) B s X₀ M₀ N₀ b₀)
    (hX : IsPrimitiveRepresentation (leaf V s t) B s X M N b)
    {K : E3 → E3} {Φ : ℝ → E3 → E3} {ε₀ : ℝ} (hε₀ : ε₀ = 1 ∨ ε₀ = -1)
    (hK : ∀ u, K (X₀ u) = fderiv ℝ X₀ u (ε₀ • ((N₀ : ℝ), (M₀ : ℝ))))
    (hΦ : ∀ u : ℝ × ℝ, ∀ v : ℝ, Φ v (X₀ u) = X₀ (u + v • ε₀ • ((N₀ : ℝ), (M₀ : ℝ)))) :
    ∃ ε : ℝ, (ε = 1 ∨ ε = -1) ∧ (∀ u, K (X u) = fderiv ℝ X u (ε • ((N : ℝ), (M : ℝ)))) ∧
      ∀ u : ℝ × ℝ, ∀ v : ℝ, Φ v (X u) = X (u + v • ε • ((N : ℝ), (M : ℝ))) := by
  obtain ⟨L, hL, d, hXd⟩ := leaf_change hF hcpt hX.1 hX₀.1
  have hpm := phase_unique (phase_change_pair hX.2 hL hXd) hX₀.2
  have hdet : L.det = L 0 0 * L 1 1 - L 0 1 * L 1 0 := Matrix.det_fin_two L
  obtain ⟨σ, hσ, hM₀, hN₀⟩ : ∃ σ : ℤ, (σ = 1 ∨ σ = -1) ∧
      M₀ = σ * (M * L 0 0 - N * L 1 0) ∧ N₀ = σ * (N * L 1 1 - M * L 0 1) := by
    rcases hpm with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · exact ⟨1, Or.inl rfl, by rw [h1]; ring, by rw [h2]; ring⟩
    · exact ⟨-1, Or.inr rfl, by rw [h1]; ring, by rw [h2]; ring⟩
  have hLu : L.det = 1 ∨ L.det = -1 := Int.isUnit_iff.1 hL
  set ε : ℝ := ε₀ * ((σ * L.det : ℤ) : ℝ) with hε
  -- `L k₀ = σ det L (N, M)`
  have hvec : ∀ c : ℝ,
      ((L 0 0 : ℝ) * (c • ((N₀ : ℝ), (M₀ : ℝ))).1 + L 0 1 * (c • ((N₀ : ℝ), (M₀ : ℝ))).2,
        (L 1 0 : ℝ) * (c • ((N₀ : ℝ), (M₀ : ℝ))).1 + L 1 1 * (c • ((N₀ : ℝ), (M₀ : ℝ))).2) =
      (c * ((σ * L.det : ℤ) : ℝ)) • ((N : ℝ), (M : ℝ)) := by
    intro c
    rw [hM₀, hN₀, hdet]
    ext <;> simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul] <;> push_cast <;> ring
  have hXfun : X₀ = fun u => X (changeAngles L d u) := funext hXd
  have hXdiff := chart_differentiable hX.1
  -- every point of the leaf is reached by `X₀`
  have hsurj : ∀ u, ∃ u₀, X₀ u₀ = X u := fun u => by
    have : X u ∈ Set.range X₀ := by rw [hX₀.1.range_eq]; exact chart_mem hX.1 u
    exact this
  refine ⟨ε, ?_, fun u => ?_, fun u v => ?_⟩
  · rcases hε₀ with rfl | rfl <;> rcases hσ with rfl | rfl <;> rcases hLu with h | h <;>
      simp [hε, h]
  · obtain ⟨u₀, hu₀⟩ := hsurj u
    rw [← hu₀, hK u₀, hXfun, fderiv_comp_changeAngles hXdiff L d u₀]
    rw [hXd] at hu₀
    rw [fderiv_eq_of_eq hF hX.1 hu₀, hvec ε₀]
  · obtain ⟨u₀, hu₀⟩ := hsurj u
    rw [← hu₀, hΦ u₀ v, hXd, changeAngles_add]
    rw [hXd] at hu₀
    have e : ((L 0 0 : ℝ) * (v • ε₀ • ((N₀ : ℝ), (M₀ : ℝ))).1 +
        L 0 1 * (v • ε₀ • ((N₀ : ℝ), (M₀ : ℝ))).2,
        (L 1 0 : ℝ) * (v • ε₀ • ((N₀ : ℝ), (M₀ : ℝ))).1 +
        L 1 1 * (v • ε₀ • ((N₀ : ℝ), (M₀ : ℝ))).2) = v • ε • ((N : ℝ), (M : ℝ)) := by
      rw [smul_smul, hvec (v * ε₀), smul_smul, hε, mul_assoc]
    rw [e]
    exact chart_eq_add hX.1 hu₀ _

end QS.JointBoozer
