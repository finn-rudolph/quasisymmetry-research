module

public import QS.Proofs.HierarchyTubeLaplace
public import QS.Proofs.HierarchyFieldSmooth
public import QS.Proofs.HierarchyFibreJets
public import QS.Proofs.AxisJetRegularity
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Tactic.Ring

/-! The local harmonic potential and the equations actually differentiated in the hierarchy.
All identities hold on an open set in the three parameters, including where the tube scale vanishes. -/

@[expose] public section

namespace QS.BishopTube

open scoped ContDiff Topology
open DirectionalJets

noncomputable section

variable {N : Set E3} {B : E3 → E3} {σ e₁ e₂ : ℝ → E3} {I : Set ℝ}

def pull (σ e₁ e₂ : ℝ → E3) (f : E3 → ℝ) (p : Sheet) := f (tube σ e₁ e₂ p.1 p.2)

def tubeMap (σ e₁ e₂ : ℝ → E3) (p : Sheet) := tube σ e₁ e₂ p.1 p.2

def scale (σ e₁ e₂ : ℝ → E3) (p : Sheet) := stretch σ e₁ e₂ p.1 p.2

def tFlux (σ e₁ e₂ : ℝ → E3) (B : E3 → E3) (p : Sheet) := flux σ e₁ e₂ B p.1 p.2

def xFlux (σ e₁ e₂ : ℝ → E3) (B : E3 → E3) (p : Sheet) := normalFlux σ e₁ e₂ B p.1 (e₁ p.1) p.2

def yFlux (σ e₁ e₂ : ℝ → E3) (B : E3 → E3) (p : Sheet) := normalFlux σ e₁ e₂ B p.1 (e₂ p.1) p.2

def bracket (f g : Sheet → ℝ) (p : Sheet) := dir ex f p * dir ey g p - dir ey f p * dir ex g p

theorem smooth_tube (hv : IsVacuumArc N B σ I) (hf : IsBishopFrameOn σ e₁ e₂ I) (hI : IsOpen I) :
    ContDiffOn ℝ ∞ (tubeMap σ e₁ e₂) (Prod.fst ⁻¹' I) := by
  have hσ := hv.contDiffOn_curve hI
  obtain ⟨h₁,h₂⟩ := hf.contDiffOn_normals hI hσ
  exact ((hσ.comp contDiff_fst.contDiffOn (fun _ h => h)).add
    ((contDiff_fst.comp contDiff_snd).contDiffOn.smul
      (h₁.comp contDiff_fst.contDiffOn (fun _ h => h)))).add
        ((contDiff_snd.comp contDiff_snd).contDiffOn.smul (h₂.comp contDiff_fst.contDiffOn (fun _ h => h)))

structure Equations (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (U : Set Sheet) (χ : E3 → ℝ) : Prop where
  smoothPotential : ContDiffOn ℝ ∞ (pull σ e₁ e₂ χ) U
  smoothT : ContDiffOn ℝ ∞ (tFlux σ e₁ e₂ B) U
  smoothX : ContDiffOn ℝ ∞ (xFlux σ e₁ e₂ B) U
  smoothY : ContDiffOn ℝ ∞ (yFlux σ e₁ e₂ B) U
  smoothF : ContDiffOn ℝ ∞ (pull σ e₁ e₂ (fieldF B)) U
  smoothG : ContDiffOn ℝ ∞ (pull σ e₁ e₂ (fieldG B)) U
  smoothH : ContDiffOn ℝ ∞ (pull σ e₁ e₂ (fieldH B)) U
  gradient : ∀ p ∈ U,
    let c := pull σ e₁ e₂ χ
    dir es c p = scale σ e₁ e₂ p * tFlux σ e₁ e₂ B p ∧
    dir ex c p = xFlux σ e₁ e₂ B p ∧ dir ey c p = yFlux σ e₁ e₂ B p
  divergence : ∀ p ∈ U,
    let K := complexCurvature σ e₁ e₂ p.1
    dir es (tFlux σ e₁ e₂ B) p + scale σ e₁ e₂ p *
      (dir ex (xFlux σ e₁ e₂ B) p + dir ey (yFlux σ e₁ e₂ B) p) =
      K.re * xFlux σ e₁ e₂ B p + K.im * yFlux σ e₁ e₂ B p
  norm : ∀ p ∈ U, pull σ e₁ e₂ (fieldF B) p =
    tFlux σ e₁ e₂ B p ^ 2 + xFlux σ e₁ e₂ B p ^ 2 + yFlux σ e₁ e₂ B p ^ 2
  along : ∀ f : E3 → ℝ, ContDiffOn ℝ ∞ (pull σ e₁ e₂ f) U →
    (∀ p ∈ U, DifferentiableAt ℝ f (tubeMap σ e₁ e₂ p)) → ∀ p ∈ U,
    let u := pull σ e₁ e₂ f
    scale σ e₁ e₂ p * pull σ e₁ e₂ (fieldDeriv B f) p =
      tFlux σ e₁ e₂ B p * dir es u p +
      scale σ e₁ e₂ p * (xFlux σ e₁ e₂ B p * dir ex u p + yFlux σ e₁ e₂ B p * dir ey u p)
  volume : ∀ p ∈ U,
    let F := pull σ e₁ e₂ (fieldF B)
    let G := pull σ e₁ e₂ (fieldG B)
    let c := pull σ e₁ e₂ χ
    scale σ e₁ e₂ p * pull σ e₁ e₂ (fieldW B) p =
      dir es F p * bracket G c p + dir es G p * bracket c F p + dir es c p * bracket F G p

  smoothW : ContDiffOn ℝ ∞ (pull σ e₁ e₂ (fieldW B)) U
  smoothKx : ContDiffOn ℝ ∞ (fun p : Sheet => (complexCurvature σ e₁ e₂ p.1).re) U
  smoothKy : ContDiffOn ℝ ∞ (fun p : Sheet => (complexCurvature σ e₁ e₂ p.1).im) U
  smoothScale : ContDiffOn ℝ ∞ (scale σ e₁ e₂) U
  differentiableFG : ∀ p ∈ U, DifferentiableAt ℝ (fieldF B) (tubeMap σ e₁ e₂ p) ∧
    DifferentiableAt ℝ (fieldG B) (tubeMap σ e₁ e₂ p)

theorem dirs {f : Sheet → ℝ} {U : Set Sheet} (hU : IsOpen U) (hf : ContDiffOn ℝ ∞ f U)
    {p : Sheet} (hp : p ∈ U) :
    dir es f p = deriv (fun s => f (s,p.2)) p.1 ∧
    dir ex f p = partialFG (fun y => f (p.1,y)) 1 0 p.2 ∧
    dir ey f p = partialFG (fun y => f (p.1,y)) 0 1 p.2 := by
  refine ⟨?_,(slice_partial hU hf hp 1 0).symm,(slice_partial hU hf hp 0 1).symm⟩
  simpa [iteratedDeriv_one,jet,word] using (slice_arclength hU hf hp 1).symm

theorem exists_equations (hv : IsVacuumArc N B σ I) (hf : IsBishopFrameOn σ e₁ e₂ I) (hI : IsOpen I)
    {s : ℝ} (hs : s ∈ I) : ∃ U : Set Sheet, IsOpen U ∧ (s,0) ∈ U ∧ ∃ χ, Equations B σ e₁ e₂ U χ := by
  obtain ⟨r,hr,hball,χ,hχ,hgrad⟩ := hv.local_harmonic_potential (hv.image_subset ⟨s,hs,rfl⟩)
  let U : Set Sheet := (Prod.fst ⁻¹' I) ∩ (tubeMap σ e₁ e₂ ⁻¹' Metric.ball (σ s) r)
  have hT := smooth_tube hv hf hI
  have hU : IsOpen U := hT.continuousOn.isOpen_inter_preimage (hI.preimage continuous_fst) Metric.isOpen_ball
  have hTube := hT.mono (Set.inter_subset_left (t := tubeMap σ e₁ e₂ ⁻¹' Metric.ball (σ s) r))
  have hmap : Set.MapsTo (tubeMap σ e₁ e₂) U N := fun _ hp => hball hp.2
  have hPull {f : E3 → ℝ} (hd : ContDiffOn ℝ ∞ f N) : ContDiffOn ℝ ∞ (pull σ e₁ e₂ f) U := hd.comp hTube hmap
  have hC : ContDiffOn ℝ ∞ (pull σ e₁ e₂ χ) U := hχ.comp hTube (fun _ hp => hp.2)
  have hB := hv.contDiffOn.comp hTube hmap
  have hσ := hv.contDiffOn_curve hI
  obtain ⟨h₁,h₂⟩ := hf.contDiffOn_normals hI hσ
  have hfst : Set.MapsTo Prod.fst U I := fun _ hp => hp.1
  have ht : ContDiffOn ℝ ∞ (tFlux σ e₁ e₂ B) U :=
    hB.inner ℝ ((hσ.deriv_of_isOpen hI (by simp)).comp contDiff_fst.contDiffOn hfst)
  have hx : ContDiffOn ℝ ∞ (xFlux σ e₁ e₂ B) U :=
    (h₁.comp contDiff_fst.contDiffOn hfst).inner ℝ hB
  have hy : ContDiffOn ℝ ∞ (yFlux σ e₁ e₂ B) U :=
    (h₂.comp contDiff_fst.contDiffOn hfst).inner ℝ hB
  have cov {f : E3 → ℝ} (hu : ContDiffOn ℝ ∞ (pull σ e₁ e₂ f) U) {p : Sheet} (hp : p ∈ U)
      (hd : DifferentiableAt ℝ f (tubeMap σ e₁ e₂ p)) :
      let v := _root_.gradient f (tubeMap σ e₁ e₂ p)
      dir es (pull σ e₁ e₂ f) p = scale σ e₁ e₂ p * inner ℝ v (deriv σ p.1) ∧
      dir ex (pull σ e₁ e₂ f) p = inner ℝ v (e₁ p.1) ∧ dir ey (pull σ e₁ e₂ f) p = inner ℝ v (e₂ p.1) := by
    obtain ⟨d₀,d₁,d₂⟩ := dirs hU hu hp
    obtain ⟨g₀,g₁,g₂⟩ := covector hv hf hp.1 p.2 hd
    exact ⟨d₀.trans g₀,d₁.trans g₁,d₂.trans g₂⟩
  have hK := (hv.contDiffOn_axisData hI hf).1.comp contDiff_fst.contDiffOn hfst
  have hKx := Complex.reCLM.contDiff.comp_contDiffOn hK
  have hKy := Complex.imCLM.contDiff.comp_contDiffOn hK
  have hscl : ContDiffOn ℝ ∞ (scale σ e₁ e₂) U := (contDiffOn_const.sub
    ((contDiff_fst.comp contDiff_snd).contDiffOn.mul hKx)).sub ((contDiff_snd.comp contDiff_snd).contDiffOn.mul hKy)
  refine ⟨U,hU,⟨hs,by simpa [tubeMap,tube] using hr⟩,χ,hC,ht,hx,hy,hPull hv.contDiffOn_F,
    hPull hv.contDiffOn_G,hPull hv.contDiffOn_H,?_,?_,?_,?_,?_,hPull hv.contDiffOn_W,hKx,hKy,hscl,fun p hp =>
    ⟨(hv.contDiffOn_F.contDiffAt (hv.isOpen.mem_nhds (hmap hp))).differentiableAt (by simp),
      (hv.contDiffOn_G.contDiffAt (hv.isOpen.mem_nhds (hmap hp))).differentiableAt (by simp)⟩⟩
  · intro p hp
    have dh := (hgrad _ hp.2).1
    have hg : gradient χ (tube σ e₁ e₂ p.1 p.2) = B (tube σ e₁ e₂ p.1 p.2) := dh.gradient
    simpa only [hg,tFlux,flux,xFlux,yFlux,normalFlux,tubeMap,real_inner_comm (e₁ p.1),
      real_inner_comm (e₂ p.1)] using cov hC hp dh.differentiableAt
  · intro p hp
    rw [(dirs hU ht hp).1,(dirs hU hx hp).2.1,(dirs hU hy hp).2.2]
    exact laplace hv hf hI hp.1 p.2 (hmap hp)
  · intro p hp
    have he := frame_inner hf hp.1 (B (tubeMap σ e₁ e₂ p)) (B (tubeMap σ e₁ e₂ p))
    simpa only [real_inner_self_eq_norm_sq,fieldF,pull,tFlux,flux,xFlux,yFlux,normalFlux,tubeMap,
      sq,real_inner_comm (e₁ p.1),real_inner_comm (e₂ p.1)] using he
  · intro f hu hd p hp
    obtain ⟨d₀,d₁,d₂⟩ := cov hu hp (hd p hp)
    dsimp only
    rw [d₀,d₁,d₂]
    change _ * fderiv ℝ f _ (B _) = _
    rw [← inner_gradient_left,frame_inner hf hp.1]
    simp only [tFlux,xFlux,yFlux,normalFlux,flux,tubeMap,real_inner_comm (e₁ p.1),real_inner_comm (e₂ p.1)]
    ring
  · intro p hp
    have hn := hv.isOpen.mem_nhds (hmap hp)
    have dh := (hgrad _ hp.2).1
    have dv := volume hv hf hp.1 p.2 ((hv.contDiffOn_F.contDiffAt hn).differentiableAt (by simp))
      ((hv.contDiffOn_G.contDiffAt hn).differentiableAt (by simp)) dh.differentiableAt
    dsimp only
    rw [bracket,bracket,bracket,(dirs hU (hPull hv.contDiffOn_F) hp).1,(dirs hU (hPull hv.contDiffOn_G) hp).1,
        (dirs hU hC hp).1,(dirs hU (hPull hv.contDiffOn_F) hp).2.1,(dirs hU (hPull hv.contDiffOn_G) hp).2.1,
        (dirs hU hC hp).2.1,(dirs hU (hPull hv.contDiffOn_F) hp).2.2,(dirs hU (hPull hv.contDiffOn_G) hp).2.2,
        (dirs hU hC hp).2.2]
    have hg : gradient χ (tube σ e₁ e₂ p.1 p.2) = B (tube σ e₁ e₂ p.1 p.2) := dh.gradient
    simpa only [hg,scale,pull,fieldW,area,axial,normalX,normalY] using dv

end
end QS.BishopTube
