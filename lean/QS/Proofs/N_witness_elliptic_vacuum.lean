module

public import QS.Statements.N_witness_elliptic_vacuum
import QS.Proofs.N_witness_lemmas
import Mathlib.Analysis.Calculus.FDeriv.Pow
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Analysis.Calculus.ContDiff.WithLp
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! The witness `QS.N_witness_elliptic_vacuum`: the unit circle, the complement of the `z`-axis, `B = K/s`,
`u = K + (xz, yz, 1 - s - z²)`; the bracket is nonzero at `(1, 0, 1)`, the circle is elliptic at `(1, 0, 0)`
(`lean/statements/N.md`, Witnesses). -/

namespace QS

open NWitness

open scoped ContDiff

/-- `u = K + (xz, yz, 1 - s - z²)`. -/
private noncomputable def u3 (y : E3) : E3 :=
  !₂[-(y 1) + y 0 * y 2, y 0 + y 1 * y 2, 1 - (y 0 ^ 2 + y 1 ^ 2) - y 2 ^ 2]

private theorem u3_deriv (x : E3) :
    DifferentiableAt ℝ u3 x ∧ ∀ v, fderiv ℝ u3 x v =
      !₂[-(v 1) + (x 2 * v 0 + x 0 * v 2), v 0 + (x 2 * v 1 + x 1 * v 2),
        -(2 * x 0 * v 0 + 2 * x 1 * v 1) - 2 * x 2 * v 2] := by
  have c := hasFDerivAt_coord x
  have h0 : HasFDerivAt (𝕜 := ℝ) (fun y => u3 y 0) _ x := (c 1).neg.add ((c 0).mul (c 2))
  have h1 : HasFDerivAt (𝕜 := ℝ) (fun y => u3 y 1) _ x := (c 0).add ((c 1).mul (c 2))
  have h2 : HasFDerivAt (𝕜 := ℝ) (fun y => u3 y 2) _ x :=
    ((hasFDerivAt_const (1 : ℝ) x).sub (((c 0).pow 2).add ((c 1).pow 2))).sub ((c 2).pow 2)
  refine ⟨differentiableAt_of_components h0 h1 h2, fun v => ?_⟩
  rw [fderiv_of_components h0 h1 h2 v]
  ext i
  fin_cases i <;> simp <;> ring

private theorem contDiff_u3 : ContDiff ℝ 1 u3 := contDiff_euclidean.2 fun i => by
  fin_cases i
  · show ContDiff ℝ 1 (fun y : E3 => -(y 1) + y 0 * y 2)
    fun_prop
  · show ContDiff ℝ 1 (fun y : E3 => y 0 + y 1 * y 2)
    fun_prop
  · show ContDiff ℝ 1 (fun y : E3 => 1 - (y 0 ^ 2 + y 1 ^ 2) - y 2 ^ 2)
    fun_prop

private theorem divergence_u3 (x : E3) : divergence u3 x = 0 := by
  simp [divergence, partialDeriv, (u3_deriv x).2, Fin.sum_univ_three]
  ring

private theorem inner_u3_Bvac {x : E3} (hx : x ∈ offAxis) : inner ℝ (u3 x) (Bvac x) = 1 := by
  have hne : x 0 ^ 2 + x 1 ^ 2 ≠ 0 := ne_of_gt hx
  rw [inner_eq]
  simp [u3, Bvac]
  field_simp
  ring

private theorem u3_circle (t : ℝ) : u3 (circle t) = deriv circle t := by
  rw [deriv_circle]
  ext i
  fin_cases i <;> simp [u3, circle]

private theorem bracket_ne : VectorField.lieBracket ℝ u3 Bvac !₂[1, 0, 1] ≠ 0 := by
  have hq : (!₂[1, 0, 1] : E3) ∈ offAxis := by simp [offAxis]
  intro h
  have h1 := congrArg (fun v : E3 => v 1) h
  rw [VectorField.lieBracket, (Bvac_deriv hq).2, (u3_deriv _).2] at h1
  simp [u3, Bvac] at h1
  norm_num at h1

private theorem elliptic : IsEllipticAt circle Bvac u3 0 := by
  right
  intro v hv hv0
  rw [mem_normalPlane_circle] at hv
  have hv1 : v 1 = 0 := by simpa using hv
  have hp : circle 0 ∈ offAxis := circle_mem_offAxis 0
  have hpos := sq_pos_of_ne_zero hv0
  rw [beta_eq (Bvac_deriv hp).1 (u3_deriv _).1, (Bvac_deriv hp).2, (u3_deriv _).2, cross_eq, cross_eq,
    inner_eq]
  simp [circle, Bvac, u3, hv1] at hpos ⊢
  nlinarith [sq_nonneg (v 0), sq_nonneg (v 2)]

public theorem N_witness_elliptic_vacuum.proof : N_witness_elliptic_vacuum :=
  ⟨circle, 2 * Real.pi, offAxis, Bvac, u3, circle_isClosedCurve, isOpen_offAxis, range_circle_subset,
    contDiffOn_Bvac, contDiff_u3.contDiffOn, fun _ hx => curl_Bvac hx, fun _ hx => divergence_Bvac hx,
    fun x _ => divergence_u3 x, fun _ hx => inner_u3_Bvac hx,
    fun t => by rw [Bvac_circle]; exact deriv_circle_ne_zero t,
    fun t => by rw [Bvac_circle]; exact Submodule.mem_span_singleton_self _,
    fun t => by rw [u3_circle, Bvac_circle]; exact Submodule.mem_span_singleton_self _,
    ⟨!₂[1, 0, 1], by simp [offAxis], bracket_ne⟩, ⟨0, elliptic⟩⟩

/-- The conditions listed in `N_witness_elliptic_vacuum` are all those of a C^∞ pair except `[u, B] = 0`:
together with it they give a pair. -/
public theorem N_witness_elliptic_vacuum.complete (h : N_witness_elliptic_vacuum) :
    ∃ (γ : ℝ → E3) (L : ℝ) (N : Set E3) (B u : E3 → E3), IsClosedCurve γ L ∧
      ((∀ x ∈ N, VectorField.lieBracket ℝ u B x = 0) → IsPair ∞ γ N B u) ∧
      (∃ x ∈ N, VectorField.lieBracket ℝ u B x ≠ 0) ∧ ∃ t, IsEllipticAt γ B u t := by
  obtain ⟨γ, L, N, B, u, hγ, h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13⟩ := h
  exact ⟨γ, L, N, B, u, hγ, fun hb => ⟨by simp, h1, h2, h3, h4, h5, h6, h7, hb, h8, h9, h10, h11⟩, h12, h13⟩

end QS
