module

public import QS.Defs.AxisData
public import QS.Proofs.N_witness_lemmas
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.FDeriv.WithLp
import Mathlib.Analysis.Calculus.ContDiff.WithLp
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Analysis.Calculus.Deriv.Prod

/-! Lemmas on the definitions of `QS/Defs/AxisData.lean` and `QS/Defs/Frames.lean`, used by the witnesses of
`QS.Bridge` and `QS.QZero`: restriction of an arc and of a frame to fewer parameters; the evaluation map at a point of the chart exists and is unique; the unit circle with
its inward normal and the vertical unit vector is an arc with a parallel frame, of complex curvature `1`. -/

@[expose] public section

namespace QS

open TStar

noncomputable section

/-! ### Restriction to a smaller set of parameters -/

theorem IsAxisArc.mono {γ : ℝ → E3} {B : E3 → E3} {σ : ℝ → E3} {I I' : Set ℝ} (h : IsAxisArc γ B σ I)
    (hI : I' ⊆ I) : IsAxisArc γ B σ I' where
  mem_range := fun s hs => h.mem_range s (hI hs)
  hasDerivAt := fun s hs => h.hasDerivAt s (hI hs)
  norm_B := fun s hs => h.norm_B s (hI hs)

theorem IsBishopFrameOn.mono {σ e₁ e₂ : ℝ → E3} {I I' : Set ℝ} (h : IsBishopFrameOn σ e₁ e₂ I) (hI : I' ⊆ I) :
    IsBishopFrameOn σ e₁ e₂ I' where
  unitSpeed := fun s hs => h.unitSpeed s (hI hs)
  differentiableAt_T := fun s hs => h.differentiableAt_T s (hI hs)
  norm_e₁ := fun s hs => h.norm_e₁ s (hI hs)
  inner_T_e₁ := fun s hs => h.inner_T_e₁ s (hI hs)
  e₂_eq := fun s hs => h.e₂_eq s (hI hs)
  hasDerivAt_e₁ := fun s hs => h.hasDerivAt_e₁ s (hI hs)
  hasDerivAt_e₂ := fun s hs => h.hasDerivAt_e₂ s (hI hs)

/-! ### Points of the chart -/

/-- Evaluation of the polynomials in the seven coordinates and the three inverse variables at `p`, with the
inverse variables at the inverses. -/
def polyEval (p : Coord → ℂ) : Poly →ₐ[ℂ] ℂ :=
  MvPolynomial.aeval (Sum.elim p (fun j => (p (position j))⁻¹))

theorem relations_le_ker_polyEval {p : Coord → ℂ} (hp : ∀ j, p (position j) ≠ 0) :
    relations ≤ RingHom.ker (polyEval p).toRingHom := by
  apply Ideal.span_le.mpr
  rintro _ ⟨i, rfl⟩
  change polyEval p (relation i) = 0
  simp [relation, polyEval, x, xi, hp i]

/-- The evaluation map of the chart ring at a point `p` with `p t`, `p c`, `p d` nonzero. -/
def chartEval (p : Coord → ℂ) (hp : ∀ j, p (position j) ≠ 0) : ChartRing →ₐ[ℂ] ℂ :=
  Ideal.Quotient.liftₐ relations (polyEval p) (fun _ h => relations_le_ker_polyEval hp h)

theorem isChartPoint_chartEval (p : Coord → ℂ) (hp : ∀ j, p (position j) ≠ 0) :
    IsChartPoint (chartEval p hp) p := fun i => by
  change polyEval p (x i) = p i
  simp [polyEval, x]

/-- A point with `p t`, `p c`, `p d` nonzero is a point of the chart: its evaluation map exists. -/
theorem isChartPoint_exists {p : Coord → ℂ} (hp : ∀ j, p (position j) ≠ 0) :
    ∃ φ : ChartRing →ₐ[ℂ] ℂ, IsChartPoint φ p :=
  ⟨chartEval p hp, isChartPoint_chartEval p hp⟩

theorem coord_mul_proj_xi (j : Fin 3) : coord (position j) * proj (xi j) = 1 := by
  have h : proj (relation j) = 0 :=
    Ideal.Quotient.eq_zero_iff_mem.mpr (Ideal.subset_span ⟨j, rfl⟩)
  have e : x (position j) * xi j = relation j + 1 := by simp [relation]
  rw [coord, ← map_mul, e, map_add, h, map_one, zero_add]

/-- If an evaluation map at `p` exists, then `p t`, `p c`, `p d` are nonzero. -/
theorem IsChartPoint.ne_zero {φ : ChartRing →ₐ[ℂ] ℂ} {p : Coord → ℂ} (h : IsChartPoint φ p) (j : Fin 3) :
    p (position j) ≠ 0 := by
  intro h0
  have h1 := congrArg φ (coord_mul_proj_xi j)
  rw [map_mul, h, h0, zero_mul, map_one] at h1
  exact zero_ne_one h1

/-- The evaluation map at a point of the chart is unique. -/
theorem IsChartPoint.unique {φ ψ : ChartRing →ₐ[ℂ] ℂ} {p : Coord → ℂ} (h : IsChartPoint φ p)
    (h' : IsChartPoint ψ p) : φ = ψ := by
  have inv (χ : ChartRing →ₐ[ℂ] ℂ) (hχ : IsChartPoint χ p) (j : Fin 3) :
      χ (proj (xi j)) = (p (position j))⁻¹ := by
    have h1 := congrArg χ (coord_mul_proj_xi j)
    rw [map_mul, hχ, map_one] at h1
    exact eq_inv_of_mul_eq_one_right h1
  apply Ideal.Quotient.algHom_ext
  apply MvPolynomial.algHom_ext
  rintro (i | j)
  · exact (h i).trans (h' i).symm
  · exact (inv φ h j).trans (inv ψ h' j).symm

end

end QS

namespace QS.AxisWitness

open NWitness

noncomputable section

/-! ### The unit circle as an arc with a parallel frame -/

/-- A curve in `E3` given by components has the derivative given by the derivatives of the components. -/
theorem hasDerivAt_vec {f0 f1 f2 : ℝ → ℝ} {d0 d1 d2 t : ℝ} (h0 : HasDerivAt f0 d0 t) (h1 : HasDerivAt f1 d1 t)
    (h2 : HasDerivAt f2 d2 t) : HasDerivAt (fun r => (!₂[f0 r, f1 r, f2 r] : E3)) !₂[d0, d1, d2] t := by
  have h : HasDerivAt (fun r => ![f0 r, f1 r, f2 r]) ![d0, d1, d2] t := by
    rw [hasDerivAt_pi]
    intro i
    fin_cases i
    exacts [h0, h1, h2]
  exact (PiLp.hasFDerivAt_toLp (𝕜 := ℝ) 2 _).comp_hasDerivAt t h

theorem norm_eq_one_of {v : E3} (h : v 0 ^ 2 + v 1 ^ 2 + v 2 ^ 2 = 1) : ‖v‖ = 1 := by
  have h2 : ‖v‖ ^ 2 = 1 := by
    rw [← real_inner_self_eq_norm_sq, inner_eq]
    linarith
  rw [← Real.sqrt_sq (norm_nonneg v), h2, Real.sqrt_one]

/-- The inward unit normal `-(cos s, sin s, 0)` of the unit circle. -/
def inward (s : ℝ) : E3 := !₂[-Real.cos s, -Real.sin s, 0]

/-- The vertical unit vector `(0, 0, 1)`. -/
def ez : E3 := !₂[0, 0, 1]

theorem deriv_circle_fun : deriv circle = fun t => (!₂[-Real.sin t, Real.cos t, 0] : E3) := funext deriv_circle

theorem hasDerivAt_deriv_circle (t : ℝ) : HasDerivAt (deriv circle) (inward t) t := by
  rw [deriv_circle_fun]
  have h := hasDerivAt_vec (Real.hasDerivAt_sin t).neg (Real.hasDerivAt_cos t) (hasDerivAt_const t (0 : ℝ))
  have e : inward t = (!₂[-Real.cos t, -Real.sin t, 0] : E3) := rfl
  rw [e]
  exact h

theorem deriv_deriv_circle (t : ℝ) : deriv (deriv circle) t = inward t := (hasDerivAt_deriv_circle t).deriv

theorem hasDerivAt_inward (t : ℝ) : HasDerivAt inward !₂[Real.sin t, -Real.cos t, 0] t := by
  have h := hasDerivAt_vec (Real.hasDerivAt_cos t).neg (Real.hasDerivAt_sin t).neg (hasDerivAt_const t (0 : ℝ))
  have e : inward = fun r => (!₂[-Real.cos r, -Real.sin r, 0] : E3) := rfl
  rw [e]
  simpa using h

theorem norm_deriv_circle (t : ℝ) : ‖deriv circle t‖ = 1 := by
  rw [deriv_circle]
  apply norm_eq_one_of
  simp

/-- The unit circle with the frame `(e₁, e₂) = (inward normal, vertical vector)` is an arclength-parametrized
curve with a positively oriented parallel frame. -/
theorem isBishopFrameOn_circle : IsBishopFrameOn circle inward (fun _ => ez) Set.univ where
  unitSpeed := fun s _ => norm_deriv_circle s
  differentiableAt_T := fun s _ => (hasDerivAt_deriv_circle s).differentiableAt
  norm_e₁ := fun s _ => by
    apply norm_eq_one_of
    simp [inward]
  inner_T_e₁ := fun s _ => by
    rw [deriv_circle, inner_eq]
    simp [inward]
    ring
  e₂_eq := fun s _ => by
    rw [deriv_circle, cross_eq]
    ext i
    fin_cases i
    · simp [inward, ez]
    · simp [inward, ez]
    · simp [inward, ez]
      linarith [Real.sin_sq_add_cos_sq s]
  hasDerivAt_e₁ := fun s _ => by
    have e : -(inner ℝ (deriv (deriv circle) s) (inward s)) • deriv circle s
        = (!₂[Real.sin s, -Real.cos s, 0] : E3) := by
      rw [deriv_deriv_circle, deriv_circle, inner_eq]
      have hcs := Real.sin_sq_add_cos_sq s
      ext i
      fin_cases i
      · simp [inward]
        linear_combination (Real.sin s) * hcs
      · simp [inward]
        linear_combination (-Real.cos s) * hcs
      · simp [inward]
    rw [e]
    exact hasDerivAt_inward s
  hasDerivAt_e₂ := fun s _ => by
    have e : -(inner ℝ (deriv (deriv circle) s) ez) • deriv circle s = (0 : E3) := by
      rw [deriv_deriv_circle, inner_eq]
      simp [inward, ez]
    rw [e]
    exact hasDerivAt_const s ez

theorem complexCurvature_circle (s : ℝ) : complexCurvature circle inward (fun _ => ez) s = 1 := by
  rw [complexCurvature, deriv_deriv_circle, inner_eq, inner_eq]
  apply Complex.ext
  · simp [inward]
    nlinarith [Real.sin_sq_add_cos_sq s]
  · simp [inward, ez]

/-- The unit circle is an arc of itself, parametrized by arclength along a field `B` that equals the unit tangent
on it. -/
theorem isAxisArc_circle {B : E3 → E3} (hB : ∀ t, B (circle t) = deriv circle t) :
    IsAxisArc circle B circle Set.univ where
  mem_range := fun s _ => ⟨s, rfl⟩
  hasDerivAt := fun s _ => by
    rw [hB, deriv_circle]
    exact hasDerivAt_circle s
  norm_B := fun s _ => by
    rw [hB]
    exact norm_deriv_circle s

end

end QS.AxisWitness
