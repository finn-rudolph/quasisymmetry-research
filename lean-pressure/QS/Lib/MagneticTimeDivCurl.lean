module

public import QS.Defs.Space
public import Mathlib.Analysis.Calculus.ContDiff.Defs
public import Mathlib.Analysis.Calculus.FDeriv.Basic
public import Mathlib.MeasureTheory.Integral.Bochner.Basic
public import Mathlib.MeasureTheory.Measure.Haar.InnerProductSpace
import Mathlib.Analysis.Calculus.LineDeriv.IntegrationByParts
import Mathlib.Analysis.Calculus.FDeriv.Symmetric
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.MeasureTheory.Integral.Bochner.ContinuousLinearMap

/-! Lane M210. The `L²` div–curl identity on `ℝ³`, the elliptic input of the `divCurl` field of
`NormScale` (`QS/Lib/MagneticTimeNorms.lean`):

for a `C²` vector field `w` with compact support,
`Σ_{a,b} ‖∂_b w_a‖₂² = ‖div w‖₂² + ½ Σ_{a,b} ‖∂_b w_a − ∂_a w_b‖₂²` (`integral_divCurl`).

It rests on `∫ ∂_u f ∂_v g = ∫ ∂_v f ∂_u g` (`integral_fderiv_mul_fderiv_swap`, two integrations by
parts and the symmetry of `D²g`). With `w = χ ∂^β v` for a cutoff `χ` this gives the interior estimate of
`NormScale.divCurl` with one power of `δ⁻¹` (see `swarm/M210/result.md`). -/

public section

namespace QS.MagneticTime

open MeasureTheory

private theorem integral_fderiv_mul_eq {f g : E3 → ℝ} (hf : ContDiff ℝ 2 f) (hg : ContDiff ℝ 2 g)
    (hfc : HasCompactSupport f) (u v : E3) :
    ∫ x, fderiv ℝ f x u * fderiv ℝ g x v =
      -∫ x, f x * fderiv ℝ (fderiv ℝ g) x u v := by
  have hG : ContDiff ℝ 1 (fun y => fderiv ℝ g y v) :=
    (hg.fderiv_right (m := 1) (by norm_num)).clm_apply contDiff_const
  have hf1 : ContDiff ℝ 1 (fun y => fderiv ℝ f y u) :=
    (hf.fderiv_right (m := 1) (by norm_num)).clm_apply contDiff_const
  have hGd : ∀ x, fderiv ℝ (fun y => fderiv ℝ g y v) x u = fderiv ℝ (fderiv ℝ g) x u v := by
    intro x
    have h2 : DifferentiableAt ℝ (fderiv ℝ g) x :=
      ((hg.fderiv_right (m := 1) (by norm_num)).differentiable (by norm_num)) x
    rw [fderiv_clm_apply h2 (differentiableAt_const v)]
    simp
  have h := integral_mul_fderiv_eq_neg_fderiv_mul_of_integrable (μ := volume) (f := f)
    (g := fun y => fderiv ℝ g y v) (v := u) ?_ ?_ ?_ ?_ ?_
  · simp only [hGd] at h
    rw [h, neg_neg]
  · exact (hf1.continuous.mul hG.continuous).integrable_of_hasCompactSupport
      ((hfc.fderiv_apply (𝕜 := ℝ) u).mul_right)
  · have hc : Continuous (fun x => fderiv ℝ (fun y => fderiv ℝ g y v) x u) :=
      (hG.continuous_fderiv (by norm_num)).clm_apply continuous_const
    exact (hf.continuous.mul hc).integrable_of_hasCompactSupport hfc.mul_right
  · exact (hf.continuous.mul hG.continuous).integrable_of_hasCompactSupport hfc.mul_right
  · exact fun x _ => (hf.differentiable (by norm_num)) x
  · exact fun x _ => (hG.differentiable (by norm_num)) x

/-- `∫ ∂_u f ∂_v g = ∫ ∂_v f ∂_u g` for `C²` functions with compact support. -/
theorem integral_fderiv_mul_fderiv_swap {f g : E3 → ℝ} (hf : ContDiff ℝ 2 f) (hg : ContDiff ℝ 2 g)
    (hfc : HasCompactSupport f) (u v : E3) :
    ∫ x, fderiv ℝ f x u * fderiv ℝ g x v = ∫ x, fderiv ℝ f x v * fderiv ℝ g x u := by
  rw [integral_fderiv_mul_eq hf hg hfc u v, integral_fderiv_mul_eq hf hg hfc v u]
  congr 2
  funext x
  rw [(hg.contDiffAt.isSymmSndFDerivAt (by simp)) u v]

/-- The partial derivative `∂_b w_a`. -/
private noncomputable def pd (w : E3 → E3) (a b : Fin 3) (x : E3) : ℝ :=
  fderiv ℝ w x (EuclideanSpace.single b 1) a

private theorem pd_eq {w : E3 → E3} (hw : ContDiff ℝ 2 w) (a : Fin 3) (u : E3) (x : E3) :
    fderiv ℝ w x u a = fderiv ℝ (fun y => w y a) x u := by
  have h := ((EuclideanSpace.proj a : E3 →L[ℝ] ℝ).hasFDerivAt).comp x
    ((hw.differentiable (by norm_num)) x).hasFDerivAt
  rw [show (fun y => w y a) = (EuclideanSpace.proj a : E3 →L[ℝ] ℝ) ∘ w from rfl, h.fderiv]
  rfl

private theorem continuous_pd {w : E3 → E3} (hw : ContDiff ℝ 2 w) (a b : Fin 3) :
    Continuous (pd w a b) :=
  (EuclideanSpace.proj a : E3 →L[ℝ] ℝ).continuous.comp
    ((hw.continuous_fderiv (by norm_num)).clm_apply continuous_const)

private theorem hasCompactSupport_pd {w : E3 → E3} (hwc : HasCompactSupport w) (a b : Fin 3) :
    HasCompactSupport (pd w a b) :=
  (hwc.fderiv_apply (𝕜 := ℝ) (EuclideanSpace.single b 1)).comp_left (g := fun v : E3 => v a)
    (by simp)

private theorem integrable_pd_mul {w : E3 → E3} (hw : ContDiff ℝ 2 w) (hwc : HasCompactSupport w)
    (a b c d : Fin 3) : Integrable (fun x => pd w a b x * pd w c d x) :=
  ((continuous_pd hw a b).mul (continuous_pd hw c d)).integrable_of_hasCompactSupport
    (hasCompactSupport_pd hwc a b).mul_right

/-- **The `L²` div–curl identity** for a `C²` vector field with compact support on `ℝ³`. -/
theorem integral_divCurl {w : E3 → E3} (hw : ContDiff ℝ 2 w) (hwc : HasCompactSupport w) :
    ∑ a : Fin 3, ∑ b : Fin 3, (∫ x, (fderiv ℝ w x (EuclideanSpace.single b 1) a) ^ 2) =
      (∫ x, (∑ a : Fin 3, fderiv ℝ w x (EuclideanSpace.single a 1) a) ^ 2) +
        (1 / 2) * ∑ a : Fin 3, ∑ b : Fin 3, (∫ x, (fderiv ℝ w x (EuclideanSpace.single b 1) a -
          fderiv ℝ w x (EuclideanSpace.single a 1) b) ^ 2) := by
  change ∑ a : Fin 3, ∑ b : Fin 3, (∫ x, (pd w a b x) ^ 2) =
    (∫ x, (∑ a : Fin 3, pd w a a x) ^ 2) +
      (1 / 2) * ∑ a : Fin 3, ∑ b : Fin 3, (∫ x, (pd w a b x - pd w b a x) ^ 2)
  have hint := integrable_pd_mul hw hwc
  have hcomp : ∀ a, ContDiff ℝ 2 (fun y => w y a) := fun a =>
    (EuclideanSpace.proj a : E3 →L[ℝ] ℝ).contDiff.comp hw
  have hcompc : ∀ a, HasCompactSupport (fun y => w y a) := fun a =>
    hwc.comp_left (g := fun v : E3 => v a) (by simp)
  -- the swap: `∫ ∂_b w_a ∂_a w_b = ∫ ∂_a w_a ∂_b w_b`
  have hswap : ∀ a b, (∫ x, pd w a b x * pd w b a x) = ∫ x, pd w a a x * pd w b b x := by
    intro a b
    have h := integral_fderiv_mul_fderiv_swap (hcomp a) (hcomp b) (hcompc a)
      (EuclideanSpace.single b 1) (EuclideanSpace.single a 1)
    simp only [pd, pd_eq hw]
    exact h
  have hdiv : (∫ x, (∑ a : Fin 3, pd w a a x) ^ 2) =
      ∑ a : Fin 3, ∑ b : Fin 3, (∫ x, pd w a b x * pd w b a x) := by
    have e : ∀ x, (∑ a : Fin 3, pd w a a x) ^ 2 =
        ∑ a : Fin 3, ∑ b : Fin 3, pd w a a x * pd w b b x :=
      fun x => by rw [sq, Finset.sum_mul_sum]
    simp only [e]
    rw [integral_finsetSum _ fun a _ => integrable_finsetSum _ fun b _ => hint a a b b]
    exact Finset.sum_congr rfl fun a _ => (integral_finsetSum _ fun b _ => hint a a b b).trans
      (Finset.sum_congr rfl fun b _ => (hswap a b).symm)
  have hsq : ∀ a b, (∫ x, (pd w a b x - pd w b a x) ^ 2) =
      (∫ x, pd w a b x ^ 2) + (∫ x, pd w b a x ^ 2) - 2 * ∫ x, pd w a b x * pd w b a x := by
    intro a b
    have e : ∀ x, (pd w a b x - pd w b a x) ^ 2 =
        (pd w a b x * pd w a b x + pd w b a x * pd w b a x) - 2 * (pd w a b x * pd w b a x) :=
      fun x => by ring
    have h1 : Integrable (fun x => pd w a b x * pd w a b x + pd w b a x * pd w b a x) :=
      (hint a b a b).add (hint b a b a)
    have h2 : Integrable (fun x => 2 * (pd w a b x * pd w b a x)) := (hint a b b a).const_mul 2
    simp only [e]
    rw [integral_sub h1 h2, integral_add (hint a b a b) (hint b a b a), integral_const_mul]
    simp only [sq]
  have hcomm : ∑ a : Fin 3, ∑ b : Fin 3, (∫ x, pd w b a x ^ 2) =
      ∑ a : Fin 3, ∑ b : Fin 3, (∫ x, pd w a b x ^ 2) := Finset.sum_comm
  simp only [hsq, Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, hcomm, hdiv]
  ring

end QS.MagneticTime
