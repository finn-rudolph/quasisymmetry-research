module

public import QS.Statements.GenuineRows_witness_levels
public import QS.Proofs.Bridge_witness_profile
import Mathlib.Analysis.Calculus.ContDiff.FTaylorSeries
import Mathlib.Analysis.Calculus.ContDiff.Basic

/-! The witness `QS.GenuineRows_witness_levels`: the unit circle as an arc of the field `B₁ = ∇(φ + z log R)` of
`lean/statements/Bridge.md`, the frame (inward normal, vertical vector), `K = 1`, and the profile of `B₁` near the
circle that M171 proved to exist. On the open set of the profile `H = h(F, G)` and `W = w(F, G)`, so the residuals
vanish near every point of the arc, and every fibre coefficient is zero: every level holds. -/

@[expose] public section

namespace QS

open NWitness AxisWitness

open scoped ContDiff Topology

/-- A function of two variables that vanishes near a point has all its mixed partial derivatives zero there. -/
theorem partialFG_eq_zero_of_eventually {g : ℝ × ℝ → ℝ} {p : ℝ × ℝ} (hg : g =ᶠ[𝓝 p] fun _ => 0) (i j : ℕ) :
    partialFG g i j p = 0 := by
  unfold partialFG
  rw [(hg.iteratedFDeriv ℝ (i + j)).eq_of_nhds, iteratedFDeriv_fun_zero]
  rfl

/-- A function that vanishes near `0` has all its Taylor coefficients zero. -/
theorem taylorCoeff_eq_zero {g : ℝ × ℝ → ℝ} (hg : g =ᶠ[𝓝 0] fun _ => 0) (a b : ℕ) : taylorCoeff g a b = 0 := by
  simp [taylorCoeff, partialFG_eq_zero_of_eventually hg]

/-- A function that vanishes on an open set has all its fibre coefficients zero at the points of an arc in the
set. -/
theorem fibreCoeff_eq_zero_of_isOpen {f : E3 → ℝ} {σ e₁ e₂ : ℝ → E3} {s : ℝ} {U : Set E3} (hU : IsOpen U)
    (hs : σ s ∈ U) (hf : ∀ x ∈ U, f x = 0) (a b : ℕ) : fibreCoeff f σ e₁ e₂ s a b = 0 := by
  apply taylorCoeff_eq_zero
  have hc : Continuous (tube σ e₁ e₂ s) := by
    unfold tube
    fun_prop
  have h0 : tube σ e₁ e₂ s 0 = σ s := by simp [tube]
  have hmem : tube σ e₁ e₂ s ⁻¹' U ∈ 𝓝 (0 : ℝ × ℝ) :=
    hc.continuousAt.preimage_mem_nhds (by rw [h0]; exact hU.mem_nhds hs)
  filter_upwards [hmem] with y hy
  exact hf _ hy

/-- Around an arc inside the open set of a profile every level holds. -/
theorem isLevel_of_isProfile {B : E3 → E3} {U : Set E3} {h w : ℝ × ℝ → ℝ} (hprof : IsProfile B U h w)
    {σ e₁ e₂ : ℝ → E3} {I : Set ℝ} (hI : σ '' I ⊆ U) (n : ℕ) : IsLevel n B σ e₁ e₂ h w I := by
  intro s hs
  have hsU : σ s ∈ U := hI ⟨s, hs, rfl⟩
  refine ⟨fun a b _ => ?_, fun a b _ => ?_⟩
  · exact fibreCoeff_eq_zero_of_isOpen hprof.isOpen hsU (fun x hx => by simp [residualH, hprof.H_eq x hx]) a b
  · exact fibreCoeff_eq_zero_of_isOpen hprof.isOpen hsU (fun x hx => by simp [residualW, hprof.W_eq x hx]) a b

/-- The unit circle over `(0, 1)` is a vacuum arc of `B₁`. -/
theorem isVacuumArc_B1 : IsVacuumArc offAxis (Bnu 1) circle (Set.Ioo 0 1) :=
  ⟨(isPair_Bnu 1).isOpen, (isPair_Bnu 1).contDiffOn_B, (isPair_Bnu 1).curl_B, (isPair_Bnu 1).div_B,
    (Set.image_subset_range _ _).trans (isPair_Bnu 1).curve_subset,
    (isAxisArc_circle (Bnu_circle 1)).mono (Set.subset_univ _)⟩

theorem GenuineRows_witness_levels.proof : GenuineRows_witness_levels := by
  obtain ⟨U, h, w, hprof, hU⟩ := exists_profile_B1
  refine ⟨offAxis, Bnu 1, circle, 0, 1, inward, fun _ => ez, h, w, zero_lt_one, isVacuumArc_B1,
    isBishopFrameOn_circle.mono (Set.subset_univ _), hprof.contDiffAt_h, hprof.contDiffAt_w, hprof.w_ne_zero,
    fun s _ => ?_, fun n => isLevel_of_isProfile hprof ((Set.image_subset_range _ _).trans hU) n⟩
  rw [complexCurvature_circle]
  exact one_ne_zero

end QS
