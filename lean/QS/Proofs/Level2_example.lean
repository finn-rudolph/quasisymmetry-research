module

public import QS.Statements.Level2
public import QS.Proofs.Bridge_witness_profile
import Mathlib.Analysis.Calculus.FDeriv.CompCLM
import Mathlib.Analysis.Calculus.ContDiff.FTaylorSeries
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Level 2 on the example of its witness (`lean/statements/Level2.md`, Witnesses): for the unit circle, the field
`B₁ = ∇(φ + z log R)`, the frame (inward normal, vertical vector) and every profile of `B₁` around a point of the
circle, the four conclusions of `QS.Level2` hold at that point. This is the instance of `QS.Level2` at this pair and
frame, proved directly; it checks the definitions against each other (`K = 1`, `Q = -i/2`, `g = -i`, `W = -4`,
`h_F = 1`) and is used by no statement. -/

@[expose] public section

namespace QS.AxisWitness

open NWitness TStar

open scoped ContDiff Topology ComplexConjugate

noncomputable section

theorem hasFDerivAt_comp_sz {f : E3 → ℝ} {fh : ℝ × ℝ → ℝ} {x : E3} (hx : x ∈ offAxis)
    (hfh : DifferentiableAt ℝ fh (sz x)) (hf : ∀ y ∈ offAxis, f y = fh (sz y)) :
    HasFDerivAt f ((fderiv ℝ fh (sz x)).comp (szD x)) x :=
  (hfh.hasFDerivAt.comp x (hasFDerivAt_sz x)).congr_of_eventuallyEq
    (Filter.eventuallyEq_of_mem (isOpen_offAxis.mem_nhds hx) hf)

theorem Xh_one_zero : Xh (1, 0) = 0 := by
  simp [Xh]

theorem hasFDerivAt_Xh :
    HasFDerivAt Xh (((2 : ℝ) • ContinuousLinearMap.snd ℝ ℝ ℝ).prod ((1 / 2 : ℝ) • ContinuousLinearMap.fst ℝ ℝ ℝ))
      (1, 0) := by
  have h1 : HasFDerivAt (fun q : ℝ × ℝ => q.1) (ContinuousLinearMap.fst ℝ ℝ ℝ) ((1 : ℝ), (0 : ℝ)) :=
    hasFDerivAt_fst
  have h2 : HasFDerivAt (fun q : ℝ × ℝ => q.2) (ContinuousLinearMap.snd ℝ ℝ ℝ) ((1 : ℝ), (0 : ℝ)) :=
    hasFDerivAt_snd
  have hl : HasFDerivAt (fun q : ℝ × ℝ => Real.log q.1) _ ((1 : ℝ), (0 : ℝ)) := h1.log (by norm_num)
  have h := (h2.const_mul 2).prodMk (hl.const_mul (1 / 2 : ℝ))
  refine (h.congr_fderiv (ContinuousLinearMap.ext fun v => ?_)).congr_of_eventuallyEq
    (Filter.Eventually.of_forall fun q => ?_)
  · simp
  · refine Prod.ext rfl ?_
    simp [Xh]
    ring

theorem Hh_one_zero : Hh (1, 0) = 0 := by
  rw [Hh, Xh_one_zero, map_zero]

theorem hasFDerivAt_Hh : HasFDerivAt Hh (-ContinuousLinearMap.fst ℝ ℝ ℝ) (1, 0) := by
  have hc : DifferentiableAt ℝ (fderiv ℝ Gh) ((1 : ℝ), (0 : ℝ)) :=
    ((contDiffOn_Gh.fderiv_of_isOpen (m := ∞) isOpen_halfPlane (by simp)).contDiffAt
      (isOpen_halfPlane.mem_nhds one_zero_mem_halfPlane)).differentiableAt (by simp)
  have h := hc.hasFDerivAt.clm_apply hasFDerivAt_Xh
  rw [Xh_one_zero, hasFDerivAt_Gh.fderiv] at h
  refine h.congr_fderiv (ContinuousLinearMap.ext fun v => ?_)
  simp

/-- The first `F`-derivative of every profile of `B₁` around a point of the unit circle is `1`. -/
theorem hF_B1 {U : Set E3} {h w : ℝ × ℝ → ℝ} (hprof : IsProfile (Bnu 1) U h w) {s : ℝ} (hs : circle s ∈ U) :
    partialFG h 1 0 (1, 0) = 1 := by
  have hx := circle_mem_offAxis s
  have hsz := sz_circle s
  have dF := hasFDerivAt_comp_sz hx (differentiableAt_of_contDiffOn contDiffOn_Fh hx) (fun y hy => fieldF_B1 hy)
  have dG := hasFDerivAt_comp_sz hx (differentiableAt_of_contDiffOn contDiffOn_Gh hx) (fun y hy => fieldG_B1 hy)
  have dH := hasFDerivAt_comp_sz hx (differentiableAt_of_contDiffOn contDiffOn_Hh hx) (fun y hy => fieldH_B1 hy)
  have hFG : (fieldF (Bnu 1) (circle s), fieldG (Bnu 1) (circle s)) = ((1 : ℝ), (0 : ℝ)) := by
    rw [fieldF_B1 hx, fieldG_B1 hx, hsz]
    exact PhiFG_one_zero
  have dh : DifferentiableAt ℝ h (fieldF (Bnu 1) (circle s), fieldG (Bnu 1) (circle s)) := by
    rw [hFG]
    exact hprof.contDiffAt_h.differentiableAt (by simp)
  have dcomp := dh.hasFDerivAt.comp (circle s) (dF.prodMk dG)
  have heq : fieldH (Bnu 1) =ᶠ[𝓝 (circle s)] fun y => h (fieldF (Bnu 1) y, fieldG (Bnu 1) y) :=
    Filter.eventuallyEq_of_mem (hprof.isOpen.mem_nhds hs) hprof.H_eq
  have huniq := dH.unique (dcomp.congr_of_eventuallyEq heq)
  have e : szD (circle s) (circle s) = ((2 : ℝ), (0 : ℝ)) := by
    rw [szD_apply]
    refine Prod.ext ?_ ?_
    · simp [circle]
      linarith [Real.cos_sq_add_sin_sq s]
    · simp [circle]
  have hv := DFunLike.congr_fun huniq (circle s)
  simp only [ContinuousLinearMap.comp_apply, ContinuousLinearMap.prod_apply, e, hsz, hFG] at hv
  rw [fderiv_Fh_one_zero, hasFDerivAt_Gh.fderiv, hasFDerivAt_Hh.fderiv] at hv
  have e3 : (((-ContinuousLinearMap.fst ℝ ℝ ℝ) ((2 : ℝ), (0 : ℝ))),
      ((-2 : ℝ) • ContinuousLinearMap.snd ℝ ℝ ℝ) ((2 : ℝ), (0 : ℝ))) = (-2 : ℝ) • ((1 : ℝ), (0 : ℝ)) := by
    simp
  rw [e3, map_smul] at hv
  have e4 : partialFG h 1 0 (1, 0) = fderiv ℝ h (1, 0) (1, 0) := by
    rw [partialFG]
    exact iteratedFDeriv_one_apply _
  rw [e4]
  simp at hv
  linarith

/-- Level 2 on the example: the conclusions of `QS.Level2` for the unit circle, the field `B₁ = ∇(φ + z log R)`,
the frame (inward normal, vertical vector) and any profile of `B₁` around the point `circle s`. -/
theorem level2_B1 {U : Set E3} {h w : ℝ × ℝ → ℝ} (hprof : IsProfile (Bnu 1) U h w) {s : ℝ} (hs : circle s ∈ U) :
    HasDerivAt (complexCurvature circle inward (fun _ => ez))
        (axisG (Bnu 1) circle inward (fun _ => ez) s
          - 2 * conj (complexCurvature circle inward (fun _ => ez) s)
            * quadrupole (Bnu 1) circle inward (fun _ => ez) s) s ∧
      HasDerivAt (axisG (Bnu 1) circle inward (fun _ => ez))
        ((profileConstants h w).hF * complexCurvature circle inward (fun _ => ez) s
          - 2 * conj (axisG (Bnu 1) circle inward (fun _ => ez) s)
            * quadrupole (Bnu 1) circle inward (fun _ => ez) s) s ∧
      4 * (conj (complexCurvature circle inward (fun _ => ez) s)
        * axisG (Bnu 1) circle inward (fun _ => ez) s).im = fieldW (Bnu 1) (circle s) ∧
      h ((1 : ℝ), (0 : ℝ)) = 0 := by
  have hK : complexCurvature circle inward (fun _ => ez) = fun _ => 1 := funext complexCurvature_circle
  have hg : axisG (Bnu 1) circle inward (fun _ => ez) = fun _ => -Complex.I := by
    funext r
    simp [axisG, hK, quadrupole_B1]
    ring
  have hhF : (profileConstants h w).hF = 1 := by
    simp [profileConstants, hF_B1 hprof hs]
  have hx := circle_mem_offAxis s
  refine ⟨?_, ?_, ?_, ?_⟩
  · simp only [hg, hK, quadrupole_B1]
    convert hasDerivAt_const s (1 : ℂ) using 1
    simp
    ring
  · simp only [hg, hK, quadrupole_B1, hhF]
    convert hasDerivAt_const s (-Complex.I) using 1
    simp
    ring_nf
    simp
  · simp only [hg, hK]
    rw [fieldW_B1 hx, sz_circle, Wh_one_zero]
    simp
  · have hH := hprof.H_eq _ hs
    have e : (Fh (1, 0), Gh (1, 0)) = ((1 : ℝ), (0 : ℝ)) := PhiFG_one_zero
    rw [fieldH_B1 hx, fieldF_B1 hx, fieldG_B1 hx, sz_circle, e, Hh_one_zero] at hH
    exact hH.symm

end

end QS.AxisWitness
