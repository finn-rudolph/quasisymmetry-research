module

public import QS.Proofs.VacuumArcCalculus
public import QS.Proofs.VacuumGradient
import Mathlib.MeasureTheory.Integral.CurveIntegral.Poincare

/-! The local potential needed in M145 can be chosen on a single Euclidean ball about
any point of the arc. Its normal Taylor coefficients are taken on that ball. -/

public section

namespace QS

open scoped ContDiff Topology

theorem IsVacuumArc.local_harmonic_potential {N : Set E3} {B : E3 → E3} {σ : ℝ → E3} {I : Set ℝ}
    (hv : IsVacuumArc N B σ I) {x : E3} (hx : x ∈ N) :
    ∃ r > 0, Metric.ball x r ⊆ N ∧ ∃ χ : E3 → ℝ, ContDiffOn ℝ ∞ χ (Metric.ball x r) ∧
      ∀ y ∈ Metric.ball x r, HasGradientAt χ (B y) y ∧ divergence (gradient χ) y = 0 := by
  obtain ⟨r,hr,hU⟩ := Metric.isOpen_iff.mp hv.isOpen x hx
  let U := Metric.ball x r
  let form : E3 → E3 →L[ℝ] ℝ := fun y => innerSL ℝ (B y)
  have hw (y) (hy : y ∈ U) : HasFDerivAt form ((innerSL ℝ).comp (fderiv ℝ B y)) y :=
    (innerSL ℝ).hasFDerivAt.comp y ((hv.contDiffAt_B (hU hy)).differentiableAt (by simp)).hasFDerivAt
  have hsym (y) (hy : y ∈ U) (a b : E3) : fderiv ℝ form y a b = fderiv ℝ form y b a := by
    rw [(hw y hy).fderiv]
    change inner ℝ (fderiv ℝ B y a) b = inner ℝ (fderiv ℝ B y b) a
    rw [inner_fderiv_eq_of_curl_eq_zero (hv.curl_eq _ (hU hy)),real_inner_comm]
  obtain ⟨χ,hχ⟩ := (convex_ball x r).exists_forall_hasFDerivAt_of_fderiv_symmetric Metric.isOpen_ball
    (fun y hy => (hw y hy).differentiableAt.differentiableWithinAt) hsym
  have hgrad (y) (hy : y ∈ U) : HasGradientAt χ (B y) y := hχ y hy
  have hχdiff : ContDiffOn ℝ ∞ χ U := by
    refine (contDiffOn_infty_iff_fderiv_of_isOpen Metric.isOpen_ball).mpr ⟨fun y hy =>
      (hχ y hy).differentiableAt.differentiableWithinAt, ?_⟩
    exact ((innerSL ℝ).contDiff.comp_contDiffOn (hv.contDiffOn.mono hU)).congr (fun y hy => (hχ y hy).fderiv)
  refine ⟨r,hr,hU,χ,hχdiff,fun y hy => ⟨hgrad y hy,?_⟩⟩
  have he : gradient χ =ᶠ[nhds y] B := Filter.eventuallyEq_of_mem (Metric.isOpen_ball.mem_nhds hy)
    fun z hz => (hgrad z hz).gradient
  have hd := congrArg (fun L : E3 →L[ℝ] E3 => ∑ i : Fin 3, (L (EuclideanSpace.single i 1)) i) he.fderiv_eq
  simpa [divergence,partialDeriv] using hd.trans (hv.div_eq y (hU hy))

end QS
