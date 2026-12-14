module

public import QS.Defs.AngularAction
public import QS.Defs.RotationMatch
import QS.Proofs.ResonantBandPairing
import QS.Proofs.ResonantBandFlow
import QS.Proofs.ResonantBandCurvature
import QS.Lib.Vector3
import QS.Lib.FrenetCross
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

/-! The local geometric step of companion 32 (lane M240): near every point of the band over an
interval of zero phase speed, the generator `K` is a rotation field.

Source: S6 lines 662–730 (`rounds/R22/strategy/strategy.tex`), ACCEPTED in Q5 §§3a–b
(`rounds/R22/strategy/REVIEW.md`), with the independent check in `review/moments.md`.

Notation of S6: `F = |B|²`, `f = log |B|`, `T = B/|B|`, `∇_T T = ∇f = k N`, `L = T × N`. Since
`∇f = ∇F / (2F)`, here `N = ∇F/|∇F|`, `k = |∇F|/(2F)`, the centre of curvature is
`X + N/k = X + (2F/|∇F|²) ∇F` and `e^f / k = 2|B|³/|∇F|`.

* `strengthGrad_ne_zero` (`ResonantBandCurvature.lean`, proved): `∇F ≠ 0` (S6: `k > 0`).
* `frame_rigid` (**open**, named): near each point `L` is fixed, the centres
  `X + N/k` project to one point perpendicular to `L`, and `|B|³/|∇F|` is constant. These are the
  three conclusions of S6 lines 719–724 (“For a direct finish ...”), after the moment argument
  gives `x = y = 0` and closure gives `τ = λ = 0` (S6 702–718, Q5 §3b).
* `local_rotation` (proved here from `frame_rigid` and the pairing): with `F K = c B`, `B ⊥ ∇F`, the
  identity `L × ∇F = -(|∇F|/|B|) B` gives `L × (X - o) = (2|B|/|∇F|) B`, so
  `K = (c / (2 |B|³/|∇F|)) L × (X - o)` near each point, a constant multiple of one rotation field.

`ResonantBandGlue.lean` makes the line global on the band over `D`, and `ResonantBandFlow.lean`
derives unit speed from the exact stabilizer `2πℤ`. -/

public section

namespace QS.ResonantBand

open Filter Topology

noncomputable section

/-- The gradient `∇F` of the squared strength; `∇F = 2F ∇f` with `f = log |B|`. -/
def strengthGrad (B : E3 → E3) (y : E3) : E3 := gradient (strengthSq B) y

/-- The binormal `L = T × N` of the field line, with `T = B/|B|` and `N = ∇F/|∇F|`. -/
def frameBinormal (B : E3 → E3) (y : E3) : E3 :=
  (‖B y‖ * ‖strengthGrad B y‖)⁻¹ • cross (B y) (strengthGrad B y)

/-- The centre of curvature `X + N/k` of the field line, `k = |∇F|/(2F)`. -/
def frameCenter (B : E3 → E3) (y : E3) : E3 :=
  y + (2 * strengthSq B y / ‖strengthGrad B y‖ ^ 2) • strengthGrad B y

/-- Half of `e^f / k = 2|B|³/|∇F|`. -/
def frameRatio (B : E3 → E3) (y : E3) : ℝ := ‖B y‖ ^ 3 / ‖strengthGrad B y‖

/-- The component of `z` perpendicular to `e` (for unit `e`). -/
def perpPart (e z : E3) : E3 := z - inner ℝ z e • e

/-- **Open (named) lemma.** S6 702–730, Q5 §3b: on the band over an open interval of zero phase
speed, near every point the binormal `L`, the projection of the centre of curvature perpendicular
to `L`, and `e^f/k` are constant. (`∇F ≠ 0` there is `strengthGrad_ne_zero`, proved.) -/
theorem frame_rigid : ∀ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsRegularBand V B p s I → HasAngularLeaves V B s I →
      ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ),
        IsRegularAngularAction V B s I Φ K Ψ A a →
          ∀ D : Set ℝ, IsBandInterval I D → (∀ t ∈ D, a t = 0) →
            ∀ x ∈ V, s x ∈ D →
              ∀ᶠ y in 𝓝 x, frameBinormal B y = frameBinormal B x ∧
                perpPart (frameBinormal B x) (frameCenter B y) =
                  perpPart (frameBinormal B x) (frameCenter B x) ∧
                frameRatio B y = frameRatio B x := sorry

/-- Vector algebra of the direct finish: with `β ⊥ γ` nonzero, `e = β × γ / (|β||γ|)` and `o` the
perpendicular part of `y + (2|β|²/|γ|²) γ`, one has `e × (y - o) = (2|β|/|γ|) β`. -/
theorem cross_sub_perpPart {β γ y : E3} (hβ : β ≠ 0) (hγ : γ ≠ 0) (horth : inner ℝ β γ = 0) :
    cross ((‖β‖ * ‖γ‖)⁻¹ • cross β γ)
      (y - perpPart ((‖β‖ * ‖γ‖)⁻¹ • cross β γ) (y + (2 * ‖β‖ ^ 2 / ‖γ‖ ^ 2) • γ)) =
      (2 * ‖β‖ / ‖γ‖) • β := by
  set e := (‖β‖ * ‖γ‖)⁻¹ • cross β γ with he
  set z := y + (2 * ‖β‖ ^ 2 / ‖γ‖ ^ 2) • γ with hz
  have hnb : ‖β‖ ≠ 0 := norm_ne_zero_iff.mpr hβ
  have hng : ‖γ‖ ≠ 0 := norm_ne_zero_iff.mpr hγ
  have hsub : y - perpPart e z = inner ℝ z e • e - (2 * ‖β‖ ^ 2 / ‖γ‖ ^ 2) • γ := by
    rw [perpPart, hz]
    abel
  have heγ : cross e γ = -(‖γ‖ / ‖β‖) • β := by
    rw [he, cross_smul_left', cross_cross_eq_left, horth, real_inner_self_eq_norm_sq, zero_smul,
      zero_sub, smul_neg, smul_smul, neg_smul]
    congr 2
    field_simp
  have hee : cross e (inner ℝ z e • e) = 0 := by
    rw [cross_smul_right' (inner ℝ z e) e e, cross_self_eq_zero, smul_zero]
  have hγ' : cross e ((2 * ‖β‖ ^ 2 / ‖γ‖ ^ 2) • γ) = (2 * ‖β‖ ^ 2 / ‖γ‖ ^ 2) • cross e γ :=
    cross_smul_right' _ e γ
  rw [hsub, cross_sub_right', hee, hγ', zero_sub, heγ, neg_smul, smul_neg, neg_neg, smul_smul]
  congr 1
  field_simp

/-- Near every point of the band over `D`, `K` is a constant multiple of one rotation field. -/
theorem local_rotation : ∀ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsRegularBand V B p s I → HasAngularLeaves V B s I →
      ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ),
        IsRegularAngularAction V B s I Φ K Ψ A a →
          ∀ D : Set ℝ, IsBandInterval I D → (∀ t ∈ D, a t = 0) →
            ∀ x ∈ V, s x ∈ D → ∃ o e : E3, K =ᶠ[𝓝 x] rotationField o e := by
  intro V B p s I hband hleaves Φ K Ψ A a hact D hD hzero x hx hxD
  have hlab := hband.label
  obtain ⟨c, hc, hAc⟩ := pairing_eq_const hband hleaves hact hD hzero
  have hVD : IsOpen {y | y ∈ V ∧ s y ∈ D} :=
    hlab.smooth.continuousOn.isOpen_inter_preimage hlab.isOpen hD.2.1
  have hrig := frame_rigid V B p s I hband hleaves Φ K Ψ A a hact D hD hzero
  set e := frameBinormal B x with he
  set o := perpPart e (frameCenter B x) with ho
  set m := frameRatio B x with hm
  refine ⟨o, (c / (2 * m)) • e, ?_⟩
  filter_upwards [hVD.mem_nhds ⟨hx, hxD⟩, hrig x hx hxD] with y hy hfr
  obtain ⟨hL, hcen, hrat⟩ := hfr
  set β := B y with hβ
  set γ := strengthGrad B y with hγ
  have hBy : β ≠ 0 := hband.equilibrium.nonzero y hy.1
  have hgy : γ ≠ 0 := strengthGrad_ne_zero hband hleaves hact hD hzero hy.1 hy.2
  have hF : strengthSq B y = ‖β‖ ^ 2 := rfl
  have hF0 : strengthSq B y ≠ 0 := by rw [hF]; exact pow_ne_zero 2 (norm_ne_zero_iff.mpr hBy)
  -- `F K = c B`
  have hK : K y = (c / strengthSq B y) • β := by
    have h1 := strength_smul_generator hact hy.1 (hzero _ hy.2)
    rw [hAc _ hy.2] at h1
    rw [div_eq_inv_mul, mul_smul, ← h1, smul_smul, inv_mul_cancel₀ hF0, one_smul]
  -- `B ⊥ ∇F`
  have horth : inner ℝ β γ = 0 := by
    have h0 := hact.strength_deriv y hy.1
    rw [hK, map_smul, smul_eq_mul, fderiv_eq_inner_gradient] at h0
    rcases mul_eq_zero.mp h0 with h | h
    · exact absurd h (div_ne_zero hc hF0)
    · rw [real_inner_comm]; exact h
  have hey : e = (‖β‖ * ‖γ‖)⁻¹ • cross β γ := hL.symm
  have hoy : o = perpPart ((‖β‖ * ‖γ‖)⁻¹ • cross β γ)
      (y + (2 * ‖β‖ ^ 2 / ‖γ‖ ^ 2) • γ) := by
    rw [ho, ← hcen, ← hey]
    rfl
  have hmy : m = ‖β‖ ^ 3 / ‖γ‖ := hrat.symm
  rw [hK, rotationField_smul, rotationField, hoy, hey, cross_sub_perpPart hBy hgy horth, smul_smul,
    hmy, hF]
  have hnb : ‖β‖ ≠ 0 := norm_ne_zero_iff.mpr hBy
  have hng : ‖γ‖ ≠ 0 := norm_ne_zero_iff.mpr hgy
  congr 1
  field_simp

end

end QS.ResonantBand
