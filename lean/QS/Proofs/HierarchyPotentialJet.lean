module

public import QS.Proofs.HierarchyFieldEquations
public import QS.Proofs.HierarchyLowCoefficients
import Mathlib.Tactic.Ring

/-! The quadratic homogeneous potential is exactly the quadrupole of the frozen
axis data. This identifies the two normal Cartesian Hessian entries via the actual field. -/

public section

namespace QS.BishopTube

open DirectionalJets
open scoped Topology ContDiff

theorem smooth_fibre_at {f : Sheet → ℝ} {U : Set Sheet} (hU : IsOpen U) (hf : ContDiffOn ℝ ∞ f U)
    {s : ℝ} {y : ℝ × ℝ} (hp : (s,y) ∈ U) : ContDiffAt ℝ ∞ (fun z => f (s,z)) y :=
  (hf.contDiffAt (hU.mem_nhds hp)).comp y (contDiffAt_const.prodMk contDiffAt_id)

theorem potential_quadratic {N : Set E3} {B : E3 → E3} {σ e₁ e₂ : ℝ → E3} {I : Set ℝ}
    (hv : IsVacuumArc N B σ I) (hf : IsBishopFrameOn σ e₁ e₂ I) (hI : IsOpen I)
    {U : Set Sheet} (hU : IsOpen U) {χ : E3 → ℝ} (eqs : Equations B σ e₁ e₂ U χ)
    {s : ℝ} (hs : s ∈ I) (hp : (s,0) ∈ U) :
    2 * fibreCoeff χ σ e₁ e₂ s 0 2 = quadrupole B σ e₁ e₂ s ∧ fibreCoeff χ σ e₁ e₂ s 1 1 = 0 := by
  let C := fun y => pull σ e₁ e₂ χ (s,y)
  let A := normalFlux σ e₁ e₂ B s (e₁ s)
  let B' := normalFlux σ e₁ e₂ B s (e₂ s)
  have hu : ContDiffAt ℝ ∞ C 0 := smooth_fibre_at hU eqs.smoothPotential hp
  have hn : ∀ᶠ y : ℝ × ℝ in nhds 0, (s,y) ∈ U :=
    (continuous_const.prodMk continuous_id).continuousAt (hU.mem_nhds hp)
  have eqX : partialFG C 1 0 =ᶠ[nhds 0] A := hn.mono fun y hy =>
    ((dirs hU eqs.smoothPotential hy).2.1).symm.trans ((eqs.gradient _ hy).2.1)
  have eqY : partialFG C 0 1 =ᶠ[nhds 0] B' := hn.mono fun y hy =>
    ((dirs hU eqs.smoothPotential hy).2.2).symm.trans ((eqs.gradient _ hy).2.2)
  have hxx := ((ProfileJet.dir_X 1 0 hu).symm.trans (dir_congr eqX ProfileJet.X)).self_of_nhds
  have hxy := ((ProfileJet.dir_X 0 1 hu).symm.trans (dir_congr eqY ProfileJet.X)).self_of_nhds
  have hyy := ((ProfileJet.dir_Y 0 1 hu).symm.trans (dir_congr eqY ProfileJet.Y)).self_of_nhds
  have hd : DifferentiableAt ℝ B (tube σ e₁ e₂ s 0) := by
    simpa [tube] using (hv.contDiffAt_B (hv.image_subset ⟨s,hs,rfl⟩)).differentiableAt (by simp)
  obtain ⟨xx,_⟩ := partial_normalFlux (σ := σ) (e₁ := e₁) (e₂ := e₂) s 0 (e₁ s) hd
  obtain ⟨xy,yy⟩ := partial_normalFlux (σ := σ) (e₁ := e₁) (e₂ := e₂) s 0 (e₂ s) hd
  have h20 : partialFG C 2 0 0 = inner ℝ (e₁ s) (fderiv ℝ B (σ s) (e₁ s)) := by
    exact hxx.trans (by simpa only [tube,zero_smul,Prod.fst_zero,Prod.snd_zero,add_zero,partialFG_one_zero,ProfileJet.X,dir,A] using xx)
  have h11 : partialFG C 1 1 0 = inner ℝ (e₂ s) (fderiv ℝ B (σ s) (e₁ s)) := by
    exact hxy.trans (by simpa only [tube,zero_smul,Prod.fst_zero,Prod.snd_zero,add_zero,partialFG_one_zero,ProfileJet.X,dir,B'] using xy)
  have h02 : partialFG C 0 2 0 = inner ℝ (e₂ s) (fderiv ℝ B (σ s) (e₂ s)) := by
    exact hyy.trans (by simpa only [tube,zero_smul,Prod.fst_zero,Prod.snd_zero,add_zero,partialFG_zero_one,ProfileJet.Y,dir,B'] using yy)
  have hsym := inner_fderiv_eq_of_curl_eq_zero (hv.curl_eq _ (hv.image_subset ⟨s,hs,rfl⟩)) (e₁ s) (e₂ s)
  have htr := hv.transverse_trace hI hf hs
  change 2 * taylorCoeff C 0 2 = _ ∧ taylorCoeff C 1 1 = 0
  rw [ProfileJet.Fibre.taylor02,ProfileJet.Fibre.taylor11,h20,h02,h11]
  rw [← real_inner_comm (e₁ s) (fderiv ℝ B (σ s) (e₁ s)),← real_inner_comm (e₂ s) (fderiv ℝ B (σ s) (e₂ s)),
    ← real_inner_comm (e₂ s) (fderiv ℝ B (σ s) (e₁ s))]
  constructor
  · apply Complex.ext <;> simp [quadrupole,Complex.mul_re,Complex.mul_im,Complex.div_ofNat_re,
      Complex.div_ofNat_im] <;> linarith [hsym,real_inner_comm (e₁ s) (fderiv ℝ B (σ s) (e₂ s))]
  · rw [← Complex.ofReal_add,htr]; norm_num

end QS.BishopTube
