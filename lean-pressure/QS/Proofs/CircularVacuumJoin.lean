module

public import QS.Proofs.CircularVacuumField
public import QS.Defs.AngularAction
import QS.Lib.Vector3
import QS.Proofs.FillingExampleAngles
import Mathlib.Analysis.Calculus.FDeriv.Symmetric
import Mathlib.Analysis.Calculus.FDeriv.Prod
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.InnerProductSpace.Calculus

/-! Lane M313. The join `t = 0` of the circular vacuum collar and the thin collar.

* `P_initial`: on the circle `∂_θY = (-sin θ, cos θ)`, so `|B| = 1` there.
* `strength_deriv_join`: `d|B|² = -2/ρ · d lab` on the join. With `|B|² ∘ G = 1/|∂_θY|²`,
  `∂ₜ∂_θY = ∂_θ∂ₜY` and `∂ₜY = ρ⁻¹ (cos θ, sin θ)` on the circle give
  `∂ₜ|∂_θY|² = 2/ρ`.
* `exists_collar`: a thin collar on which `|∂_θY| > 0` and `Y` is injective modulo `2π`. -/

@[expose] public section

namespace QS.CircularVacuum

open Real FillingExample Filter Topology
open scoped ContDiff

noncomputable section

variable {Y : ℝ × ℝ → ℝ × ℝ} {δ ε : ℝ}

theorem hasDerivAt_Y_slice (h : IsCircularVacuumSolution δ Y) {t θ : ℝ}
    (ht : t ∈ Set.Ioo (-δ) δ) :
    HasDerivAt (fun θ' => Y (t, θ')) (fderiv ℝ Y (t, θ) (0, 1)) θ := by
  have hd : DifferentiableAt ℝ Y (t, θ) :=
    (h.smooth.contDiffAt ((isOpen_Ioo.prod isOpen_univ).mem_nhds ⟨ht, trivial⟩)).differentiableAt
      (by simp)
  have hl : HasDerivAt (fun r : ℝ => (t, r)) ((0 : ℝ), (1 : ℝ)) θ :=
    (hasDerivAt_const θ t).prodMk (hasDerivAt_id θ)
  exact hd.hasFDerivAt.comp_hasDerivAt θ hl

/-- `∂_θY = (-sin θ, cos θ)` on the circle. -/
theorem P_initial (h : IsCircularVacuumSolution δ Y) (u : ℝ × ℝ) :
    P Y (0, u) = (-sin u.1, cos u.1) := by
  have h1 := hasDerivAt_Y_slice h (t := 0) (θ := u.1) ⟨neg_lt_zero.2 h.pos, h.pos⟩
  have e : (fun θ' => Y (0, θ')) = fun θ' => (2 + cos θ', sin θ') := funext h.initial
  rw [e] at h1
  have h2 : HasDerivAt (fun θ' : ℝ => (2 + cos θ', sin θ')) (-sin u.1, cos u.1) u.1 :=
    ((hasDerivAt_cos u.1).const_add 2).prodMk (hasDerivAt_sin u.1)
  exact h1.unique h2

/-- A thin collar. -/
theorem exists_collar (h : IsCircularVacuumSolution δ Y) : ∃ ε, IsCollar δ ε Y := sorry

theorem hasFDerivAt_fderivY_apply (h : IsCircularVacuumSolution δ Y) {q : ℝ × ℝ}
    (hq : q ∈ Set.Ioo (-δ) δ ×ˢ (Set.univ : Set ℝ)) (w : ℝ × ℝ) :
    HasFDerivAt (fun y => fderiv ℝ Y y w) ((fderiv ℝ (fderiv ℝ Y) q).flip w) q := by
  have hYc : ContDiffAt ℝ ∞ Y q := h.smooth.contDiffAt ((isOpen_Ioo.prod isOpen_univ).mem_nhds hq)
  have hd : DifferentiableAt ℝ (fderiv ℝ Y) q :=
    (hYc.fderiv_right (m := 1) (by simp)).differentiableAt (by simp)
  have := hd.hasFDerivAt.clm_apply (hasFDerivAt_const w q)
  simpa using this

/-- `∂ₜ∂_θY = (-2 sin θ, sin² θ + 2 cos θ + cos² θ) / (2 + cos θ)²` on the circle. -/
theorem mixed_initial (h : IsCircularVacuumSolution δ Y) (θ : ℝ) :
    HasDerivAt (fun t => fderiv ℝ Y (t, θ) (0, 1))
      (-2 * sin θ / (2 + cos θ) ^ 2, (sin θ ^ 2 + 2 * cos θ + cos θ ^ 2) / (2 + cos θ) ^ 2) 0 := by
  have h0 : (0 : ℝ) ∈ Set.Ioo (-δ) δ := ⟨neg_lt_zero.2 h.pos, h.pos⟩
  have hq : ((0 : ℝ), θ) ∈ Set.Ioo (-δ) δ ×ˢ (Set.univ : Set ℝ) := ⟨h0, trivial⟩
  set D2 := fderiv ℝ (fderiv ℝ Y) ((0 : ℝ), θ)
  have hYc : ContDiffAt ℝ 2 Y ((0 : ℝ), θ) :=
    (h.smooth.contDiffAt ((isOpen_Ioo.prod isOpen_univ).mem_nhds hq)).of_le
      (WithTop.coe_le_coe.2 le_top)
  have hsym : D2 (1, 0) (0, 1) = D2 (0, 1) (1, 0) :=
    hYc.isSymmSndFDerivAt (by simp [minSmoothness_of_isRCLikeNormedField]) _ _
  -- the time derivative of `∂_θY` is the angle derivative of `∂ₜY`
  have hlt : HasDerivAt (fun t : ℝ => ((t, θ) : ℝ × ℝ)) ((1 : ℝ), (0 : ℝ)) 0 :=
    (hasDerivAt_id (0 : ℝ)).prodMk (hasDerivAt_const 0 θ)
  have hls : HasDerivAt (fun r : ℝ => (((0 : ℝ), r) : ℝ × ℝ)) ((0 : ℝ), (1 : ℝ)) θ :=
    (hasDerivAt_const θ (0 : ℝ)).prodMk (hasDerivAt_id θ)
  have hp := (hasFDerivAt_fderivY_apply h hq (0, 1)).comp_hasDerivAt_of_eq (0 : ℝ) hlt rfl
  have hT := (hasFDerivAt_fderivY_apply h hq (1, 0)).comp_hasDerivAt θ hls
  simp only [ContinuousLinearMap.flip_apply] at hp hT
  rw [hsym] at hp
  -- `∂ₜY` on the circle
  have hTe : (fun r => fderiv ℝ Y ((0 : ℝ), r) (1, 0)) =
      fun r => ((2 + cos r)⁻¹ * cos r, (2 + cos r)⁻¹ * sin r) := by
    funext r
    have e := h.equation 0 h0 r
    have hP := P_initial h (r, 0)
    simp only [P] at hP
    rw [e, hP, h.initial r]
    simp
  have hc : ∀ r, 2 + cos r ≠ 0 := fun r => by linarith [neg_one_le_cos r]
  have hi := ((hasDerivAt_cos θ).const_add 2).inv (hc θ)
  have hx : HasDerivAt (fun r => ((2 + cos r)⁻¹ * cos r, (2 + cos r)⁻¹ * sin r))
      (-(-sin θ) / (2 + cos θ) ^ 2 * cos θ + (2 + cos θ)⁻¹ * -sin θ,
        -(-sin θ) / (2 + cos θ) ^ 2 * sin θ + (2 + cos θ)⁻¹ * cos θ) θ :=
    (hi.mul (hasDerivAt_cos θ)).prodMk (hi.mul (hasDerivAt_sin θ))
  have e : D2 (0, 1) (1, 0) = (-(-sin θ) / (2 + cos θ) ^ 2 * cos θ + (2 + cos θ)⁻¹ * -sin θ,
      -(-sin θ) / (2 + cos θ) ^ 2 * sin θ + (2 + cos θ)⁻¹ * cos θ) := by
    have hT' : HasDerivAt (fun r => fderiv ℝ Y ((0 : ℝ), r) (1, 0)) (D2 (0, 1) (1, 0)) θ := hT
    rw [hTe] at hT'
    exact hT'.unique hx
  rw [e] at hp
  refine hp.congr_deriv ?_
  have h2 := hc θ
  ext <;> simp only <;> field_simp <;> ring

/-- `∂ₜ |∂_θY|⁻² = -2/ρ` on the circle. -/
theorem join_time_deriv (h : IsCircularVacuumSolution δ Y) (u : ℝ × ℝ) :
    HasDerivAt (fun t => (n2 Y (t, u))⁻¹) (-2 / (2 + cos u.1)) 0 := by
  have hp := mixed_initial h u.1
  have h1' := (hasFDerivAt_fst (𝕜 := ℝ) (p := fderiv ℝ Y (0, u.1) (0, 1))).comp_hasDerivAt
    (0 : ℝ) hp
  have h2' := (hasFDerivAt_snd (𝕜 := ℝ) (p := fderiv ℝ Y (0, u.1) (0, 1))).comp_hasDerivAt
    (0 : ℝ) hp
  have h1 : HasDerivAt (fun t => (fderiv ℝ Y (t, u.1) (0, 1)).1)
      (-2 * sin u.1 / (2 + cos u.1) ^ 2) 0 := h1'
  have h2 : HasDerivAt (fun t => (fderiv ℝ Y (t, u.1) (0, 1)).2)
      ((sin u.1 ^ 2 + 2 * cos u.1 + cos u.1 ^ 2) / (2 + cos u.1) ^ 2) 0 := h2'
  have hP := P_initial h u
  simp only [P] at hP
  have hc : 2 + cos u.1 ≠ 0 := by linarith [neg_one_le_cos u.1]
  have hsc := sin_sq_add_cos_sq u.1
  have hN : HasDerivAt
      (fun t => (fderiv ℝ Y (t, u.1) (0, 1)).1 ^ 2 + (fderiv ℝ Y (t, u.1) (0, 1)).2 ^ 2)
      (2 / (2 + cos u.1)) 0 := by
    refine ((h1.pow 2).add (h2.pow 2)).congr_deriv ?_
    rw [hP]
    simp only [Nat.cast_ofNat]
    norm_num
    field_simp
    linear_combination (2 + cos u.1) * hsc
  have hN0 : (fderiv ℝ Y (0, u.1) (0, 1)).1 ^ 2 + (fderiv ℝ Y (0, u.1) (0, 1)).2 ^ 2 = 1 := by
    rw [hP, neg_sq, hsc]
  have hinv := hN.inv (by rw [hN0]; norm_num)
  refine hinv.congr_deriv ?_
  rw [hN0]
  ring

/-- The first label derivative of the strength on the join. -/
theorem strength_deriv_join (h : IsCircularVacuumSolution δ Y) (C : IsCollar δ ε Y)
    (u : ℝ × ℝ) :
    fderiv ℝ (strengthSq (field Y ε)) (G Y (0, u)) =
      (-2 / (2 + cos u.1)) • fderiv ℝ (lab Y ε) (G Y (0, u)) := by
  have h0 : (0 : ℝ) ∈ Set.Ioo (-ε) ε := ⟨neg_lt_zero.2 C.pos, C.pos⟩
  have hm : ((0, u) : Q) ∈ slab ε := mem_slab.2 h0
  have hmδ := slab_mono C.le hm
  have hFG : ∀ m' ∈ slab ε, strengthSq (field Y ε) (G Y m') = (n2 Y m')⁻¹ := by
    intro m' hm'
    rw [strengthSq, field_G h C hm', H, norm_sq_frame]
    have := (C.n2_pos m' hm').ne'
    simp only [n2] at this ⊢
    field_simp; ring
  have hV := V_open h C
  have hx : G Y (0, u) ∈ V Y ε := ⟨_, hm, rfl⟩
  have hFd : DifferentiableAt ℝ (strengthSq (field Y ε)) (G Y (0, u)) := by
    have hB := ((field_smooth h C).contDiffAt (hV.mem_nhds hx)).differentiableAt (by simp)
    exact hB.norm_sq ℝ
  have hGd : DifferentiableAt ℝ (G Y) (0, u) := (contDiffAt_G h hmδ).differentiableAt (by simp)
  have hcomp := hFd.hasFDerivAt.comp ((0, u) : Q) hGd.hasFDerivAt
  have hev : (strengthSq (field Y ε) ∘ G Y) =ᶠ[𝓝 ((0, u) : Q)] fun m' => (n2 Y m')⁻¹ := by
    filter_upwards [(isOpen_slab ε).mem_nhds hm] with m' hm'
    exact hFG m' hm'
  have hf := hcomp.congr_of_eventuallyEq hev.symm
  set L := (fderiv ℝ (strengthSq (field Y ε)) (G Y (0, u))).comp (fderiv ℝ (G Y) (0, u))
  have hL1 : L (1, (0, 0)) = -2 / (2 + cos u.1) := by
    have hl : HasDerivAt (fun t : ℝ => ((t, u) : Q)) ((1 : ℝ), ((0 : ℝ), (0 : ℝ))) 0 :=
      (hasDerivAt_id (0 : ℝ)).prodMk (hasDerivAt_const 0 u)
    have := hf.comp_hasDerivAt_of_eq (0 : ℝ) hl rfl
    exact this.unique (join_time_deriv h u)
  have hL2 : ∀ v : ℝ × ℝ, L (0, v) = 0 := by
    intro v
    have hl : HasFDerivAt (fun v : ℝ × ℝ => ((0, v) : Q))
        ((0 : ℝ × ℝ →L[ℝ] ℝ).prod (ContinuousLinearMap.id ℝ (ℝ × ℝ))) u :=
      (hasFDerivAt_const 0 u).prodMk (hasFDerivAt_id u)
    have h2 := hf.comp u hl
    have hconst : (fun v : ℝ × ℝ => (n2 Y (0, v))⁻¹) = fun _ => (1 : ℝ) := by
      funext v
      simp only [n2, P_initial h v]
      rw [neg_sq, sin_sq_add_cos_sq, inv_one]
    have h3 : HasFDerivAt (fun v : ℝ × ℝ => (n2 Y (0, v))⁻¹) (0 : ℝ × ℝ →L[ℝ] ℝ) u := by
      rw [hconst]; exact hasFDerivAt_const 1 u
    have := congrArg (fun M : ℝ × ℝ →L[ℝ] ℝ => M v) (h2.unique h3)
    simpa using this
  have key : ∀ w : Q, fderiv ℝ (strengthSq (field Y ε)) (G Y (0, u)) (dG Y (0, u) w) =
      -2 / (2 + cos u.1) * w.1 := by
    intro w
    have e1 : fderiv ℝ (strengthSq (field Y ε)) (G Y (0, u)) (dG Y (0, u) w) = L w := by
      simp [L, fderiv_G_eq h hmδ]
    have hw : w = w.1 • ((1 : ℝ), ((0 : ℝ), (0 : ℝ))) + ((0 : ℝ), w.2) := by ext <;> simp
    rw [e1, hw, map_add, map_smul, hL1, hL2]
    simp [smul_eq_mul, mul_comm]
  ext1 v
  obtain ⟨w, rfl⟩ := dG_surjective h C hm v
  rw [key w, smul_apply, (gradient_lab_G h C hm).2 w, smul_eq_mul]

end

end QS.CircularVacuum
