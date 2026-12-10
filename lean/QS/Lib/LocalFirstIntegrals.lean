module

public import Mathlib.Analysis.Calculus.ContDiff.Defs
public import Mathlib.Analysis.Calculus.FDeriv.Basic
import Mathlib.Analysis.Calculus.InverseFunctionTheorem.ContDiff
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Calculus.Deriv.Comp

/-! Local factorization of a smooth invariant by transverse coordinates. -/

public section

namespace QS

open Set Filter
open scoped Topology ContDiff

variable {E F G : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [NormedAddCommGroup F] [NormedSpace ℝ F] [NormedAddCommGroup G] [NormedSpace ℝ G]

private theorem eventually_differentiableAt_of_smooth {f : E → F} {x : E} (h : ContDiffAt ℝ ∞ f x) :
    ∀ᶠ y in 𝓝 x, DifferentiableAt ℝ f y :=
  ((h.of_le (show (1 : WithTop ℕ∞) ≤ ∞ by simp)).eventually (by simp)).mono fun _ h => h.differentiableAt one_ne_zero

omit [NormedSpace ℝ F] in
/-- A function with vanishing derivative in its first coordinate factors through its second coordinate
on a smaller product neighbourhood. -/
theorem eventually_eq_slice_of_deriv_eq_zero {J : ℝ × F → G} {c : ℝ} {q : F}
    (h : ∀ᶠ z in 𝓝 (c,q), HasDerivAt (fun r => J (r,z.2)) 0 z.1) :
    ∀ᶠ z in 𝓝 (c,q), J z = J (c,z.2) := by
  obtain ⟨I, hI, V, hV, hrect⟩ := mem_nhds_prod_iff.mp h
  obtain ⟨a,b,hc,hab⟩ := mem_nhds_iff_exists_Ioo_subset.mp hI
  filter_upwards [prod_mem_nhds (Ioo_mem_nhds hc.1 hc.2) hV] with z hz
  have hd (r : ℝ) (hr : r ∈ Ioo a b) : HasDerivAt (fun t => J (t,z.2)) 0 r :=
    hrect (show (r,z.2) ∈ I ×ˢ V from ⟨hab hr, hz.2⟩)
  exact isOpen_Ioo.is_const_of_deriv_eq_zero isPreconnected_Ioo
    (fun r hr => (hd r hr).differentiableAt.differentiableWithinAt)
    (fun r hr => (hd r hr).deriv) hz.1 hc

/-- Suppose Φ = (χ,P) is a chart at p and a vector field v differentiates Φ to (1,0).
Every smooth invariant J of v then factors locally as j ∘ P, with a smooth germ j.
Only differentiability of v's invariants enters, and v itself needs no regularity. -/
theorem local_factor_of_invariant [CompleteSpace E] {Φ : E → ℝ × F} {J : E → G} {p : E}
    (hΦ : ContDiffAt ℝ ∞ Φ p) (hJ : ContDiffAt ℝ ∞ J p) {e : E ≃L[ℝ] ℝ × F}
    (he : HasFDerivAt Φ (e : E →L[ℝ] ℝ × F) p) {v : E → E}
    (hv : ∀ᶠ x in 𝓝 p, fderiv ℝ Φ x (v x) = (1,0) ∧ fderiv ℝ J x (v x) = 0) :
    ∃ j : F → G, ContDiffAt ℝ ∞ j (Φ p).2 ∧ ∀ᶠ x in 𝓝 p, J x = j (Φ x).2 := by
  let ψ := hΦ.localInverse he (by simp)
  have hψp : ψ (Φ p) = p := hΦ.localInverse_apply_image he (by simp)
  have hψ : ContDiffAt ℝ ∞ ψ (Φ p) := hΦ.to_localInverse he (by simp)
  have hleft : ψ ∘ Φ =ᶠ[𝓝 p] id := (hΦ.hasStrictFDerivAt he (by simp)).eventually_left_inverse
  have hright : Φ ∘ ψ =ᶠ[𝓝 (Φ p)] id := (hΦ.hasStrictFDerivAt he (by simp)).eventually_right_inverse
  have ht : Tendsto ψ (𝓝 (Φ p)) (𝓝 p) := by simpa only [hψp] using hψ.continuousAt.tendsto
  let K := J ∘ ψ
  have hK : ContDiffAt ℝ ∞ K (Φ p) := (show ContDiffAt ℝ ∞ J (ψ (Φ p)) by rwa [hψp]).comp _ hψ
  have hslice : ∀ᶠ z in 𝓝 (Φ p), HasDerivAt (fun r => K (r,z.2)) 0 z.1 := by
    filter_upwards [ht.eventually hv, ht.eventually hleft.eventuallyEq_nhds, hright, eventually_differentiableAt_of_smooth hψ,
      ht.eventually (eventually_differentiableAt_of_smooth hJ), ht.eventually (eventually_differentiableAt_of_smooth hΦ)] with z hz hl hr hdψ hdJ hdΦ
    change Φ (ψ z) = z at hr
    have hdψ' : DifferentiableAt ℝ ψ (Φ (ψ z)) := by rwa [hr]
    have hD := DFunLike.congr_fun (hl.fderiv_eq (𝕜 := ℝ)) (v (ψ z))
    rw [fderiv_comp (ψ z) hdψ' hdΦ, ContinuousLinearMap.comp_apply, hr, hz.1, fderiv_id] at hD
    have hι := (hasDerivAt_id z.1).prodMk (hasDerivAt_const z.1 z.2)
    have hh := (hdJ.hasFDerivAt.comp z hdψ.hasFDerivAt).comp_hasDerivAt z.1 hι
    change HasDerivAt (fun r => K (r,z.2))
      (fderiv ℝ J (ψ z) (fderiv ℝ ψ z (1,0))) z.1 at hh
    rwa [hD, ContinuousLinearMap.id_apply, hz.2] at hh
  let j := fun q => K ((Φ p).1,q)
  refine ⟨j, hK.comp (f := fun q => ((Φ p).1,q)) (Φ p).2 (contDiffAt_const.prodMk contDiffAt_id), ?_⟩
  have hs := eventually_eq_slice_of_deriv_eq_zero hslice
  filter_upwards [hΦ.continuousAt.tendsto.eventually hs, hleft] with x hx hl
  change J (ψ (Φ x)) = j (Φ x).2 at hx
  change ψ (Φ x) = x at hl
  rwa [hl] at hx

end QS
