module

public import QS.Statements.N_witness_elliptic
import QS.Proofs.N_witness_lemmas
import Mathlib.Analysis.Calculus.FDeriv.Pow
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Analysis.Calculus.ContDiff.WithLp
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

/-! The witness `QS.N_witness_elliptic`: the unit circle, the complement of the `z`-axis, `u = K`,
`B = ((-y - xz)/s, (x - yz)/s, s - 1)`; `curl B` is nonzero at `(0, 1, 0)`, the circle is elliptic at every
point (`lean/statements/N.md`, Witnesses). -/

namespace QS

open NWitness

open scoped ContDiff

/-- `B = ((-y - xz)/s, (x - yz)/s, s - 1)`, `s = x² + y²`. -/
private noncomputable def B2 (y : E3) : E3 :=
  !₂[(-(y 1) - y 0 * y 2) / (y 0 ^ 2 + y 1 ^ 2), (y 0 - y 1 * y 2) / (y 0 ^ 2 + y 1 ^ 2),
    y 0 ^ 2 + y 1 ^ 2 - 1]

private theorem B2_deriv {x : E3} (hx : x ∈ offAxis) :
    DifferentiableAt ℝ B2 x ∧ ∀ v, fderiv ℝ B2 x v =
      !₂[((x 2 * (x 0 ^ 2 - x 1 ^ 2) + 2 * x 0 * x 1) * v 0 +
            (x 1 ^ 2 - x 0 ^ 2 + 2 * x 0 * x 1 * x 2) * v 1) / (x 0 ^ 2 + x 1 ^ 2) ^ 2 -
          x 0 * v 2 / (x 0 ^ 2 + x 1 ^ 2),
        ((x 1 ^ 2 - x 0 ^ 2 + 2 * x 0 * x 1 * x 2) * v 0 +
            (x 2 * (x 1 ^ 2 - x 0 ^ 2) - 2 * x 0 * x 1) * v 1) / (x 0 ^ 2 + x 1 ^ 2) ^ 2 -
          x 1 * v 2 / (x 0 ^ 2 + x 1 ^ 2),
        2 * x 0 * v 0 + 2 * x 1 * v 1] := by
  have hne : x 0 ^ 2 + x 1 ^ 2 ≠ 0 := ne_of_gt hx
  have c := hasFDerivAt_coord x
  have hs : HasFDerivAt (𝕜 := ℝ) (fun y : E3 => y 0 ^ 2 + y 1 ^ 2) _ x := ((c 0).pow 2).add ((c 1).pow 2)
  have h0 : HasFDerivAt (𝕜 := ℝ) (fun y => B2 y 0) _ x :=
    hasFDerivAt_div ((c 1).neg.sub ((c 0).mul (c 2))) hs hne
  have h1 : HasFDerivAt (𝕜 := ℝ) (fun y => B2 y 1) _ x :=
    hasFDerivAt_div ((c 0).sub ((c 1).mul (c 2))) hs hne
  have h2 : HasFDerivAt (𝕜 := ℝ) (fun y => B2 y 2) _ x := hs.sub (hasFDerivAt_const (1 : ℝ) x)
  refine ⟨differentiableAt_of_components h0 h1 h2, fun v => ?_⟩
  rw [fderiv_of_components h0 h1 h2 v]
  ext i
  fin_cases i <;> simp <;> field_simp <;> ring

private theorem contDiffOn_B2 : ContDiffOn ℝ ∞ B2 offAxis := by
  refine contDiffOn_euclidean.2 fun i => ?_
  have hs : ContDiffOn ℝ ∞ (fun y : E3 => y 0 ^ 2 + y 1 ^ 2) offAxis := by fun_prop
  fin_cases i
  · show ContDiffOn ℝ ∞ (fun y : E3 => (-(y 1) - y 0 * y 2) / (y 0 ^ 2 + y 1 ^ 2)) offAxis
    exact (by fun_prop : ContDiffOn ℝ ∞ (fun y : E3 => -(y 1) - y 0 * y 2) offAxis).div hs
      (fun y hy => ne_of_gt hy)
  · show ContDiffOn ℝ ∞ (fun y : E3 => (y 0 - y 1 * y 2) / (y 0 ^ 2 + y 1 ^ 2)) offAxis
    exact (by fun_prop : ContDiffOn ℝ ∞ (fun y : E3 => y 0 - y 1 * y 2) offAxis).div hs
      (fun y hy => ne_of_gt hy)
  · show ContDiffOn ℝ ∞ (fun y : E3 => y 0 ^ 2 + y 1 ^ 2 - 1) offAxis
    fun_prop

private theorem divergence_B2 {x : E3} (hx : x ∈ offAxis) : divergence B2 x = 0 := by
  have hne : x 0 ^ 2 + x 1 ^ 2 ≠ 0 := ne_of_gt hx
  simp [divergence, partialDeriv, (B2_deriv hx).2, Fin.sum_univ_three]
  field_simp
  ring

private theorem bracket_K_B2 {x : E3} (hx : x ∈ offAxis) : VectorField.lieBracket ℝ K B2 x = 0 := by
  have hne : x 0 ^ 2 + x 1 ^ 2 ≠ 0 := ne_of_gt hx
  rw [VectorField.lieBracket, (B2_deriv hx).2, (K_deriv x).2]
  ext i
  fin_cases i <;> simp [K, B2] <;> field_simp <;> ring

private theorem inner_K_B2 {x : E3} (hx : x ∈ offAxis) : inner ℝ (K x) (B2 x) = 1 := by
  have hne : x 0 ^ 2 + x 1 ^ 2 ≠ 0 := ne_of_gt hx
  rw [inner_eq]
  simp [K, B2]
  field_simp
  ring

private theorem B2_circle (t : ℝ) : B2 (circle t) = deriv circle t := by
  rw [deriv_circle]
  ext i
  fin_cases i <;> simp [B2, circle]

private theorem curl_ne : curl B2 !₂[0, 1, 0] ≠ 0 := by
  have hq : (!₂[0, 1, 0] : E3) ∈ offAxis := by simp [offAxis]
  intro h
  have h0 := congrArg (fun v : E3 => v 0) h
  simp [curl, partialDeriv, (B2_deriv hq).2] at h0
  norm_num at h0

private theorem elliptic (t : ℝ) : IsEllipticAt circle B2 K t := by
  right
  intro v hv hv0
  rw [mem_normalPlane_circle] at hv
  have hp : circle t ∈ offAxis := circle_mem_offAxis t
  have hcs := Real.cos_sq_add_sin_sq t
  have hpos := sq_pos_of_ne_zero hv0
  have key : beta B2 K (circle t) v v = -2 * (Real.cos t * v 0 + Real.sin t * v 1) ^ 2 - v 2 ^ 2 := by
    rw [beta_eq (B2_deriv hp).1 (K_deriv _).1, (B2_deriv hp).2, (K_deriv _).2, cross_eq, cross_eq, inner_eq]
    simp [circle, B2, K]
    linear_combination (v 2 * (Real.sin t * v 0 - Real.cos t * v 1 - v 2)) * hcs
  have e : (Real.cos t * v 0 + Real.sin t * v 1) ^ 2 = v 0 ^ 2 + v 1 ^ 2 := by
    linear_combination (v 0 ^ 2 + v 1 ^ 2) * hcs - (-Real.sin t * v 0 + Real.cos t * v 1) * hv
  rw [key, e]
  nlinarith [sq_nonneg (v 0), sq_nonneg (v 1)]

public theorem N_witness_elliptic.proof : N_witness_elliptic :=
  ⟨circle, 2 * Real.pi, offAxis, B2, K, circle_isClosedCurve, isOpen_offAxis, range_circle_subset,
    contDiffOn_B2, contDiff_K.contDiffOn, fun _ hx => divergence_B2 hx, fun x _ => divergence_K x,
    fun _ hx => bracket_K_B2 hx, fun _ hx => inner_K_B2 hx,
    fun t => by rw [B2_circle]; exact deriv_circle_ne_zero t,
    fun t => by rw [B2_circle]; exact Submodule.mem_span_singleton_self _,
    fun t => by rw [K_circle, B2_circle]; exact Submodule.mem_span_singleton_self _,
    ⟨!₂[0, 1, 0], by simp [offAxis], curl_ne⟩, elliptic⟩

/-- The conditions listed in `N_witness_elliptic` are all those of a C^∞ pair except `curl B = 0`: together
with it they give a pair. -/
public theorem N_witness_elliptic.complete (h : N_witness_elliptic) :
    ∃ (γ : ℝ → E3) (L : ℝ) (N : Set E3) (B u : E3 → E3), IsClosedCurve γ L ∧
      ((∀ x ∈ N, curl B x = 0) → IsPair ∞ γ N B u) ∧
      (∃ x ∈ N, curl B x ≠ 0) ∧ ∀ t, IsEllipticAt γ B u t := by
  obtain ⟨γ, L, N, B, u, hγ, h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13⟩ := h
  exact ⟨γ, L, N, B, u, hγ, fun hc => ⟨by simp, h1, h2, h3, h4, hc, h5, h6, h7, h8, h9, h10, h11⟩, h12, h13⟩

end QS
