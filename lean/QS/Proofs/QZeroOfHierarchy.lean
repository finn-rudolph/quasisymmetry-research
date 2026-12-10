module

public import QS.Statements.QZeroOfHierarchy
import QS.Proofs.AxisJetRegularity
import QS.Proofs.GenuineRows_witness_levels
import Mathlib.Analysis.Calculus.IteratedDeriv.Lemmas

namespace QS

open TStar
open scoped ComplexConjugate ContDiff Topology

/-- The rows use only the real partial derivatives of the profiles. The determinant
entry, which is imaginary in profileConstants, does not occur in jetVal. -/
private noncomputable def realProfile (h w : ℝ × ℝ → ℝ) : Constants ℝ :=
  let k := profileConstants h w
  ⟨0, k.hF.re, k.hFF.re, k.hFFF.re, k.hFFFF.re, k.omF.re, k.omG.re,
    k.lFF.re, k.lFG.re, k.lGG.re, k.mFFF.re, k.mFFG.re, k.mFGG.re, k.mGGG.re⟩

private theorem zeroAxisJets {B : E3 → E3} {σ e₁ e₂ : ℝ → E3} {a b r : ℝ}
    (h w : ℝ × ℝ → ℝ) (hr : r ∈ Set.Ioo a b)
    (hz : ∀ s ∈ Set.Ioo a b, quadrupole B σ e₁ e₂ s = 0) :
    axisJets B σ e₁ e₂ (profileConstants h w) r =
      jetVal (complexCurvature σ e₁ e₂ r) (conj (complexCurvature σ e₁ e₂ r))
        (axisG B σ e₁ e₂ r) (conj (axisG B σ e₁ e₂ r)) (fun _ => 0) (fun _ => 0)
        (complexConstants (realProfile h w)) := by
  have he : quadrupole B σ e₁ e₂ =ᶠ[𝓝 r] (0 : ℝ → ℂ) :=
    Filter.eventuallyEq_of_mem (isOpen_Ioo.mem_nhds hr) hz
  have hj (j : ℕ) : iteratedDeriv j (quadrupole B σ e₁ e₂) r = 0 :=
    (he.iteratedDeriv_eq j).trans iteratedDeriv_const_zero
  simp only [axisJets, hj, map_zero]
  funext i
  match i with
  | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | _ + 20 => rfl

public theorem QZeroOfHierarchy.proof : QZeroOfHierarchy := by
  intro profile levelTwo hierarchy jets γ N B u pair σ a b arc e₁ e₂ frame U h w prof inside hz s hs t ht
  have vac := pair.isVacuumArc arc
  have formal := profile N B σ a b vac (hs.1.trans hs.2) U h w prof inside
  have levels := isLevel_of_isProfile (σ := σ) (e₁ := e₁) (e₂ := e₂) prof inside
  have l2 := (levelTwo N B σ a b vac e₁ e₂ frame h w formal).mp (levels 2)
  let K := complexCurvature σ e₁ e₂
  let g := axisG B σ e₁ e₂
  have him (r) (hr : r ∈ Set.Ioo a b) : (conj (K r) * g r).im ≠ 0 := by
    intro h0
    apply prof.w_ne_zero
    rw [← (l2 r hr).2.2.1]
    change 4 * (conj (K r) * g r).im = 0
    rw [h0, mul_zero]
  have knz (r) (hr : r ∈ Set.Ioo a b) : K r ≠ 0 := by
    intro h0
    exact him r hr (by simp [h0])
  obtain ⟨l3, l4, _⟩ := hierarchy N B σ a b vac e₁ e₂ frame h w formal knz
  obtain ⟨hK, hg, _⟩ := vac.contDiffOn_axisData isOpen_Ioo frame
  have hc := jets K g a b (realProfile h w) hK hg (fun r hr => ?_) him (fun r hr => ?_) s hs t ht
  · exact ⟨congrArg (fun z : ℂ => 1 / z) hc.1, hc.2⟩
  · obtain ⟨h1, h2, _⟩ := l2 r hr
    simpa only [realProfile, profileConstants, K, g, Complex.ofReal_re, hz r hr, mul_zero, sub_zero] using And.intro h1 h2
  · have h3 := ((l3 (levels 2)).mp (levels 3) r hr).2
    have h4 := ((l4 (levels 3)).mp (levels 4) r hr).2
    simpa only [rowAt, zeroAxisJets h w hr hz] using And.intro h3 h4

end QS
