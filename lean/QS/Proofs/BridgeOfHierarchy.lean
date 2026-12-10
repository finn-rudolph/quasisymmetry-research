module

public import QS.Statements.BridgeOfHierarchy
import QS.Proofs.AxisJetRegularity
import QS.Proofs.GenuineRows_witness_levels
import Mathlib.Analysis.Calculus.Deriv.Star
import Mathlib.Tactic.Ring

public section

namespace QS

open TStar
open scoped ContDiff ComplexConjugate

theorem deriv_conj_realCurve (f : ℝ → ℂ) :
    deriv (fun r => conj (f r)) = fun r => conj (deriv f r) := deriv.star'

theorem iteratedDeriv_conj_realCurve (f : ℝ → ℂ) (n : ℕ) :
    iteratedDeriv n (fun r => conj (f r)) = fun r => conj (iteratedDeriv n f r) := by
  induction n with
  | zero => simp [iteratedDeriv_zero]
  | succ n ih => rw [iteratedDeriv_succ, ih, deriv_conj_realCurve, iteratedDeriv_succ]

theorem curveJets_conj_axis (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (k : Constants ℂ) (s : ℝ) :
    curveJets (complexCurvature σ e₁ e₂) (fun r => conj (complexCurvature σ e₁ e₂ r))
      (axisG B σ e₁ e₂) (fun r => conj (axisG B σ e₁ e₂ r))
      (quadrupole B σ e₁ e₂) (fun r => conj (quadrupole B σ e₁ e₂ r)) k s = axisJets B σ e₁ e₂ k s := by
  simp only [curveJets, axisJets, iteratedDeriv_conj_realCurve]

theorem curveChartPoint_conj_axis (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) :
    curveChartPoint (complexCurvature σ e₁ e₂) (fun r => conj (complexCurvature σ e₁ e₂ r)) (axisG B σ e₁ e₂)
      (quadrupole B σ e₁ e₂) (fun r => conj (quadrupole B σ e₁ e₂ r)) = frameQuotient B σ e₁ e₂ := by
  funext s
  simp only [curveChartPoint, frameQuotient, deriv_conj_realCurve]

private theorem determinant_from_im (K g : ℂ) :
    K * conj g - conj K * g = -Complex.I * ((4 * (conj K * g).im : ℝ) : ℂ) / 2 := by
  apply Complex.ext <;> simp [Complex.mul_re, Complex.mul_im, Complex.div_ofNat_re, Complex.div_ofNat_im] <;> ring

theorem BridgeOfHierarchy.proof : BridgeOfHierarchy := by
  intro profile levelTwo hierarchy chart γ N B u pair σ a b arc e₁ e₂ frame U h w prof inside qnz s hs φ hφ
  have vac := pair.isVacuumArc arc
  have formal := profile N B σ a b vac (hs.1.trans hs.2) U h w prof inside
  have levels := isLevel_of_isProfile (σ := σ) (e₁ := e₁) (e₂ := e₂) prof inside
  have l2 := (levelTwo N B σ a b vac e₁ e₂ frame h w formal).mp (levels 2)
  let K := complexCurvature σ e₁ e₂
  let g := axisG B σ e₁ e₂
  let Q := quadrupole B σ e₁ e₂
  let k := profileConstants h w
  have det (r) (hr : r ∈ Set.Ioo a b) : K r * conj (g r) - conj (K r) * g r = k.dl := by
    rw [determinant_from_im, show 4 * (conj (K r) * g r).im = _ from (l2 r hr).2.2.1]
    rfl
  have hdl : k.dl ≠ 0 := by simp [k, profileConstants, prof.w_ne_zero]
  have knz (r) (hr : r ∈ Set.Ioo a b) : K r ≠ 0 := by
    intro hz
    have hd := det r hr
    simp [hz] at hd
    exact hdl hd.symm
  obtain ⟨h34, h45, h56⟩ := hierarchy N B σ a b vac e₁ e₂ frame h w formal knz
  have r3 := (h34 (levels 2)).mp (levels 3)
  have r4 := (h45 (levels 3)).mp (levels 4)
  have r5 := (h56 (levels 4)).mp (levels 5)
  obtain ⟨hK, hg, hQ⟩ := vac.contDiffOn_axisData isOpen_Ioo frame
  have bar {f : ℝ → ℂ} (hf : ContDiffOn ℝ ∞ f (Set.Ioo a b)) :
      ContDiffOn ℝ ∞ (fun r => conj (f r)) (Set.Ioo a b) :=
    Complex.conjCLE.toContinuousLinearMap.contDiff.comp_contDiffOn hf
  have real_hF : conj k.hF = k.hF := by simp [k, profileConstants]
  have c := chart K (fun r => conj (K r)) g (fun r => conj (g r)) Q (fun r => conj (Q r)) a b k
    hK (bar hK) hg (bar hg) hQ (bar hQ) (fun r hr => ?_) det hdl (fun r hr => ?_) (fun r hr => ?_) s hs φ ?_
  · rw [curveChartPoint_conj_axis] at c
    refine ⟨c.1, c.2 (fun r hr => ?_)⟩
    rw [curveJets_conj_axis]
    exact ⟨(r4 r hr).2.2.1, (r5 r hr).2.1, (r5 r hr).2.2.1, (r5 r hr).2.2.2.1⟩
  · obtain ⟨hKr,hgr,_,_⟩ := l2 r hr
    refine ⟨hKr, ?_, hgr, ?_⟩
    · have hh : HasDerivAt (fun r => conj (K r)) (conj (g r - 2 * conj (K r) * Q r)) r := hKr.star
      simpa only [map_sub, map_mul, map_ofNat, RingHomCompTriple.comp_apply, RingHom.id_apply] using hh
    · have hh : HasDerivAt (fun r => conj (g r)) (conj (k.hF * K r - 2 * conj (g r) * Q r)) r := hgr.star
      simpa only [map_sub, map_mul, map_ofNat, RingHomCompTriple.comp_apply, RingHom.id_apply, real_hF] using hh
  · exact ⟨knz r hr, (map_ne_zero _).mpr (knz r hr), qnz r hr, (map_ne_zero _).mpr (qnz r hr)⟩
  · rw [curveJets_conj_axis]
    exact ⟨(r3 r hr).2, (r4 r hr).2.1⟩
  · rw [curveChartPoint_conj_axis]
    exact hφ

end QS
