module

public import QS.Proofs.HierarchyQuadraticValue
public import QS.Proofs.HierarchyLowCoefficients
public import QS.Proofs.LevelTwo
public import QS.Proofs.HierarchyTube
public import QS.Proofs.HierarchyFieldSmooth
import Mathlib.Tactic.Ring

/-! The composition contribution to both physical degree-two H residuals. -/

public section

namespace QS.Hierarchy.Quadratic

open scoped ContDiff ComplexConjugate
open ProfileJet.Fibre

variable {N : Set E3} {B : E3 → E3} {σ e₁ e₂ : ℝ → E3} {h w : ℝ × ℝ → ℝ} {a b : ℝ}

theorem linear_FG (hv : IsVacuumArc N B σ (Set.Ioo a b)) (hf : IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b))
    {s : ℝ} (hs : s ∈ Set.Ioo a b) :
    let F := fibreCoeff (fieldF B) σ e₁ e₂ s
    let G := fibreCoeff (fieldG B) σ e₁ e₂ s
    let k := complexCurvature σ e₁ e₂ s
    let v := axisG B σ e₁ e₂ s
    F 0 1 = k ∧ F 1 0 = conj k ∧ G 0 1 = v ∧ G 1 0 = conj v := by
  have hn := hv.isOpen.mem_nhds (hv.image_subset ⟨s,hs,rfl⟩)
  obtain ⟨h₁,h₂⟩ := fibreCoeff_linear (e₁ := e₁) (e₂ := e₂) ((hv.contDiffOn_F.contDiffAt hn).differentiableAt (by simp))
  obtain ⟨g₁,g₂⟩ := fibreCoeff_linear (e₁ := e₁) (e₂ := e₂) ((hv.contDiffOn_G.contDiffAt hn).differentiableAt (by simp))
  rw [hv.normalCoeff_fieldF isOpen_Ioo hs] at h₁ h₂
  rw [hv.normalCoeff_fieldG isOpen_Ioo hf hs] at g₁ g₂
  exact ⟨h₁,h₂,g₁,g₂⟩

theorem pure_W (hv : IsVacuumArc N B σ (Set.Ioo a b)) (hf : IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b))
    (hp : IsFormalProfile h w) (lv : IsLevel 2 B σ e₁ e₂ h w (Set.Ioo a b)) {s : ℝ} (hs : s ∈ Set.Ioo a b)
    (hz : fibreCoeff (residualW B w) σ e₁ e₂ s 0 1 = 0) :
    let x := axisJets B σ e₁ e₂ (profileConstants h w) s
    fibreCoeff (fieldW B) σ e₁ e₂ s 0 1 =
      2 * Complex.I * (delta false).value x * (omF * K false + omG * g false).value x := by
  let φ := tube σ e₁ e₂ s
  let u := fieldF B ∘ φ
  let v := fieldG B ∘ φ
  let z := fieldW B ∘ φ
  have e : φ 0 = σ s := by simp [φ,tube]
  have huv : (u 0,v 0) = (1,0) := by simp [u,v,e,hv.fieldF_axis hs,hv.fieldG_axis isOpen_Ioo hs]
  have hφ : ContDiffAt ℝ ∞ φ 0 :=
    (contDiffAt_const.add (contDiffAt_fst.smul contDiffAt_const)).add (contDiffAt_snd.smul contDiffAt_const)
  have hn := hv.isOpen.mem_nhds (hv.image_subset ⟨s,hs,rfl⟩)
  rw [← e] at hn
  have hu : ContDiffAt ℝ ∞ u 0 := (hv.contDiffOn_F.contDiffAt hn).comp 0 hφ
  have hv' : ContDiffAt ℝ ∞ v 0 := (hv.contDiffOn_G.contDiffAt hn).comp 0 hφ
  have hw : ContDiffAt ℝ ∞ w (u 0,v 0) := huv ▸ hp.contDiffAt_w
  have hwc : ContDiffAt ℝ ∞ (fun y => w (u y,v y)) 0 := hw.comp 0 (hu.prodMk hv')
  change taylorCoeff (fun y => z y - w (u y,v y)) 0 1 = 0 at hz
  rw [taylor_sub ((hv.contDiffOn_W.contDiffAt hn).comp 0 hφ) hwc,sub_eq_zero,
    compose_linear hw hu hv',huv] at hz
  obtain ⟨f₁,_,g₁,_⟩ := linear_FG hv hf hs
  change taylorCoeff u 0 1 = _ at f₁
  change taylorCoeff v 0 1 = _ at g₁
  rw [f₁,g₁] at hz
  have dw := hp.contDiffAt_w.differentiableAt (by simp)
  have dfx := fderiv_logProfile_apply dw hp.w_ne_zero hp.w_ne_zero (1,0)
  have dfy := fderiv_logProfile_apply dw hp.w_ne_zero hp.w_ne_zero (0,1)
  rw [← partialFG_one_zero,← partialFG_one_zero,eq_div_iff hp.w_ne_zero] at dfx
  rw [← partialFG_zero_one,← partialFG_zero_one,eq_div_iff hp.w_ne_zero] at dfy
  have w0 := (((LevelTwo.proof N B σ a b hv e₁ e₂ hf h w hp).mp lv) s hs).2.2.1
  have wc : (w (1,0) : ℂ) = 2 * Complex.I * (complexCurvature σ e₁ e₂ s * conj (axisG B σ e₁ e₂ s) -
      conj (complexCurvature σ e₁ e₂ s) * axisG B σ e₁ e₂ s) := by
    rw [← w0]
    apply Complex.ext <;> simp [Complex.mul_im,Complex.mul_re] <;> ring
  apply hz.trans
  rw [← dfx,← dfy,Complex.ofReal_mul,Complex.ofReal_mul,wc]
  simp [delta,K,g,omF,omG,DirectionalJets.JetPoly.value,axisJets,jetVal,profileConstants]
  ring

theorem residual_H (hv : IsVacuumArc N B σ (Set.Ioo a b)) (hf : IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b))
    (hp : IsFormalProfile h w) (lv : IsLevel 2 B σ e₁ e₂ h w (Set.Ioo a b)) {s : ℝ} (hs : s ∈ Set.Ioo a b)
    (F11 : fibreCoeff (fieldF B) σ e₁ e₂ s 1 1 = f11.value (axisJets B σ e₁ e₂ (profileConstants h w) s))
    (F02 : fibreCoeff (fieldF B) σ e₁ e₂ s 0 2 = (f02 false).value (axisJets B σ e₁ e₂ (profileConstants h w) s)) :
    let x := axisJets B σ e₁ e₂ (profileConstants h w) s
    let H := fibreCoeff (fieldH B) σ e₁ e₂ s
    let R := fibreCoeff (residualH B h) σ e₁ e₂ s
    R 1 1 = H 1 1 - profile11.value x ∧ R 0 2 = H 0 2 - profile02.value x := by
  let φ := tube σ e₁ e₂ s
  let u := fieldF B ∘ φ
  let v := fieldG B ∘ φ
  let z := fieldH B ∘ φ
  let x := axisJets B σ e₁ e₂ (profileConstants h w) s
  have e : φ 0 = σ s := by simp [φ,tube]
  have huv : (u 0,v 0) = (1,0) := by simp [u,v,e,hv.fieldF_axis hs,hv.fieldG_axis isOpen_Ioo hs]
  have hφ : ContDiffAt ℝ ∞ φ 0 :=
    (contDiffAt_const.add (contDiffAt_fst.smul contDiffAt_const)).add (contDiffAt_snd.smul contDiffAt_const)
  have hn := hv.isOpen.mem_nhds (hv.image_subset ⟨s,hs,rfl⟩)
  rw [← e] at hn
  have hu : ContDiffAt ℝ ∞ u 0 := (hv.contDiffOn_F.contDiffAt hn).comp 0 hφ
  have hv' : ContDiffAt ℝ ∞ v 0 := (hv.contDiffOn_G.contDiffAt hn).comp 0 hφ
  have hz : ContDiffAt ℝ ∞ z 0 := (hv.contDiffOn_H.contDiffAt hn).comp 0 hφ
  have hh : ContDiffAt ℝ ∞ h (u 0,v 0) := huv ▸ hp.contDiffAt_h
  have hc : ContDiffAt ℝ ∞ (fun y => h (u y,v y)) 0 := hh.comp 0 (hu.prodMk hv')
  have h₀ := (((LevelTwo.proof N B σ a b hv e₁ e₂ hf h w hp).mp lv) s hs).2.2.2
  obtain ⟨hG,hFG,hGG⟩ := ProfileJet.hessian hp h₀
  obtain ⟨f₁,f₂,g₁,g₂⟩ := linear_FG hv hf hs
  change taylorCoeff u 0 1 = _ at f₁
  change taylorCoeff u 1 0 = _ at f₂
  change taylorCoeff v 0 1 = _ at g₁
  change taylorCoeff v 1 0 = _ at g₂
  change taylorCoeff u 1 1 = _ at F11
  change taylorCoeff u 0 2 = _ at F02
  obtain ⟨p11,p02⟩ := compose_quadratic hh hu hv'
  dsimp only at p11 p02
  rw [huv,hG,hFG,hGG,f₁,f₂,g₁,g₂,F11] at p11
  rw [huv,hG,hFG,hGG,f₁,g₁,F02] at p02
  change taylorCoeff (fun y => z y - h (u y,v y)) 1 1 = _ ∧ taylorCoeff (fun y => z y - h (u y,v y)) 0 2 = _
  rw [taylor_sub hz hc,taylor_sub hz hc,p11,p02]
  constructor <;> congr 1 <;>
    simp [profile11,profile02,DirectionalJets.JetPoly.value,half,K,g,hF,hFF,omF,omG,
      axisJets,jetVal,profileConstants] <;> ring

end QS.Hierarchy.Quadratic
