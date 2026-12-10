module

public import QS.Proofs.HierarchyProfileSeries
import QS.Proofs.HierarchyFieldSmooth

/-! Local realization of the higher residual rows by arrays of Taylor coefficients. -/

@[expose] public section

namespace QS.Hierarchy

open DirectionalJets BishopTube ProfileJet ProfileJet.Fibre

noncomputable section

/-- The two Cartesian arrays allow the chain rule to be used directly. Their complex
moments are exactly the F and G series in the field equations. -/
structure ResidualSeries where
  profile : ProfileSeries
  F : ℝ → Partials
  G : ℝ → Partials
  fields : AxisSeries

def ResidualSeries.H (A : ResidualSeries) (i j : ℕ) (s : ℝ) : ℂ :=
  A.fields .H i j s - ProfileSeries.composed A.profile.h (A.F s) (A.G s) i j

def ResidualSeries.W (A : ResidualSeries) (i j : ℕ) (s : ℝ) : ℂ :=
  A.fields .W i j s - ProfileSeries.composed A.profile.weight (A.F s) (A.G s) i j

structure ResidualSeries.Satisfies (A : ResidualSeries) (x : AxisLetters) (I : Set ℝ) (n : ℕ) : Prop where
  axis : TaylorAxis A.fields x I
  normalized : A.profile.Normalized x I
  fields_F : ∀ s ∈ I, ∀ i j, moment (fun a b => (A.F s a b : ℂ)) i j = A.fields .F i j s
  fields_G : ∀ s ∈ I, ∀ i j, moment (fun a b => (A.G s a b : ℂ)) i j = A.fields .G i j s
  lower_H : ∀ s ∈ I, ∀ i j, i+j+1 ≤ n → A.H i j s = 0
  lower_W : ∀ s ∈ I, ∀ i j, i+j+2 ≤ n → A.W i j s = 0
  pure : ∀ s ∈ I, A.W 0 (n-1) s = 0

variable {N : Set E3} {B : E3 → E3} {σ e₁ e₂ : ℝ → E3} {h w : Plane → ℝ} {a b : ℝ}
    (hv : IsVacuumArc N B σ (Set.Ioo a b)) (hf : IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b))
    (hp : IsFormalProfile h w)

include hv hf hp

open scoped ContDiff

/-- Given the preceding level and the new pure W constraint, the complete local row
comparison can be performed in the Taylor equations at the selected axis point. -/
theorem exists_residual_series (hK : ∀ s ∈ Set.Ioo a b, complexCurvature σ e₁ e₂ s ≠ 0)
    {n : ℕ} (hn : 3 ≤ n) (l : IsLevel n B σ e₁ e₂ h w (Set.Ioo a b))
    (hS : ∀ t ∈ Set.Ioo a b, fibreCoeff (residualW B w) σ e₁ e₂ t 0 (n-1) = 0)
    {s : ℝ} (hs : s ∈ Set.Ioo a b) :
    ∃ (I : Set ℝ) (A : ResidualSeries), s ∈ I ∧
      A.Satisfies (axisJets B σ e₁ e₂ (profileConstants h w)) I n ∧
      (∀ i j, A.H i j s = fibreCoeff (residualH B h) σ e₁ e₂ s i j) ∧
      (∀ i j, A.W i j s = fibreCoeff (residualW B w) σ e₁ e₂ s i j) := by
  obtain ⟨U,hU,hsU,χ,E⟩ := exists_equations hv hf isOpen_Ioo hs
  let I := Set.Ioo a b ∩ ((fun r : ℝ => (r,(0 : Plane))) ⁻¹' U)
  have hsI : s ∈ I := ⟨hs,hsU⟩
  let J := Formula.actual (Equation.functions B σ e₁ e₂ χ)
  let pullPart (v : E3 → ℝ) (r : ℝ) : Partials := fun i j => partialFG (v ∘ tube σ e₁ e₂ r) i j 0
  let A : ResidualSeries := ⟨ProfileSeries.physical h w,pullPart (fieldF B),pullPart (fieldG B),J⟩
  have lv := l.mono (show 2 ≤ n by omega)
  have pureW t (ht : t ∈ Set.Ioo a b) := (l t ht).2 0 1 (by omega)
  have ax := physicalTaylorAxis hv hf hp hK lv pureW hU E
  have comp (v : E3 → ℝ) (q : Plane → ℝ) (hv' : ContDiffOn ℝ ∞ v N) (hq : ContDiffAt ℝ ∞ q (1,0))
      (t : ℝ) (ht : t ∈ I) (i j : ℕ) :
      fibreCoeff (fun p => v p - q (fieldF B p,fieldG B p)) σ e₁ e₂ t i j =
        fibreCoeff v σ e₁ e₂ t i j - ProfileSeries.composed
          (fun a b => partialFG q a b (1,0)) (A.F t) (A.G t) i j := by
    let φ := tube σ e₁ e₂ t
    let f := fieldF B ∘ φ
    let g := fieldG B ∘ φ
    have at0 : φ 0 = σ t := by simp [φ,tube]
    have ctr : (f 0,g 0) = (1,0) := by simp [f,g,at0,hv.fieldF_axis ht.1,hv.fieldG_axis isOpen_Ioo ht.1]
    have hφ : ContDiffAt ℝ ∞ φ 0 :=
      (contDiffAt_const.add (contDiffAt_fst.smul contDiffAt_const)).add (contDiffAt_snd.smul contDiffAt_const)
    have hN := hv.isOpen.mem_nhds (hv.image_subset ⟨t,ht.1,rfl⟩)
    rw [← at0] at hN
    have hF : ContDiffAt ℝ ∞ f 0 := (hv.contDiffOn_F.contDiffAt hN).comp 0 hφ
    have hG : ContDiffAt ℝ ∞ g 0 := (hv.contDiffOn_G.contDiffAt hN).comp 0 hφ
    have hq' : ContDiffAt ℝ ∞ q (f 0,g 0) := ctr ▸ hq
    exact (taylor_sub ((hv'.contDiffAt hN).comp 0 hφ) (hq'.comp 0 (hF.prodMk hG)) i j).trans
      (congrArg (_ - ·) (ProfileSeries.composed_actual hF hG hq' ctr i j))
  have eH t (ht : t ∈ I) (i j : ℕ) : A.H i j t = fibreCoeff (residualH B h) σ e₁ e₂ t i j :=
    (comp _ h hv.contDiffOn_H hp.contDiffAt_h t ht i j).symm
  have eW t (ht : t ∈ I) (i j : ℕ) : A.W i j t = fibreCoeff (residualW B w) σ e₁ e₂ t i j := by
    change J .W i j t - ProfileSeries.composed (ProfileSeries.physical h w).weight _ _ i j = _
    rw [ProfileSeries.weight_physical hp]
    exact (comp _ w hv.contDiffOn_W hp.contDiffAt_w t ht i j).symm
  refine ⟨I,A,hsI,⟨ax,ProfileSeries.physical_normalized hv hf hp lv hsI (fun _ h => h.1),
    fun _ _ _ _ => rfl,fun _ _ _ _ => rfl,?_,?_,?_⟩,eH s hsI,eW s hsI⟩
  · intro t ht i j hij
    rw [eH t ht]; exact (l t ht.1).1 i j hij
  · intro t ht i j hij
    rw [eW t ht]; exact (l t ht.1).2 i j hij
  · intro t ht
    exact (eW t ht ..).trans (hS t ht.1)

end
end QS.Hierarchy
