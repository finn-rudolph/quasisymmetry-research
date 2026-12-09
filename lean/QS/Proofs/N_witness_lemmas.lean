module

public import QS.Defs.Pairs
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Angle
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.FDeriv.WithLp
import Mathlib.Analysis.Calculus.ContDiff.WithLp
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Calculus.FDeriv.Pow
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Shared lemmas of the three witnesses of (N) (`lean/statements/N.md`, Witnesses): the unit circle is a closed
curve; derivatives of vector fields on `E3` by components; the fields `K = (-y, x, 0)` and `K/s`,
`s = x² + y²`, on the complement of the `z`-axis. -/

@[expose] public section

namespace QS.NWitness

open scoped ContDiff

noncomputable section

/-! ### Components -/

theorem inner_eq (v w : E3) : inner ℝ v w = v 0 * w 0 + v 1 * w 1 + v 2 * w 2 := by
  simp [PiLp.inner_apply, Fin.sum_univ_three]
  ring

theorem cross_eq (v w : E3) :
    cross v w = !₂[v 1 * w 2 - v 2 * w 1, v 2 * w 0 - v 0 * w 2, v 0 * w 1 - v 1 * w 0] := by
  simp [cross, cross_apply]

theorem single_eq (j : Fin 3) (i : Fin 3) : (EuclideanSpace.single j (1 : ℝ) : E3) i = if i = j then 1 else 0 := by
  simp [PiLp.single_apply]

/-! ### Derivatives by components -/

/-- The derivative of a coordinate. -/
theorem hasFDerivAt_coord (x : E3) (i : Fin 3) :
    HasFDerivAt (𝕜 := ℝ) (fun y : E3 => y i) (EuclideanSpace.proj i : E3 →L[ℝ] ℝ) x :=
  PiLp.hasFDerivAt_apply (𝕜 := ℝ) 2 x i

theorem hasFDerivAt_component {F : E3 → E3} {x : E3} (hd : DifferentiableAt ℝ F x) (i : Fin 3) :
    HasFDerivAt (fun y => F y i) ((EuclideanSpace.proj i : E3 →L[ℝ] ℝ).comp (fderiv ℝ F x)) x :=
  (hasFDerivAt_coord (F x) i).comp x hd.hasFDerivAt

/-- A field with differentiable components is differentiable, and its derivative has the derivatives of the
components as components. -/
theorem differentiableAt_of_components {F : E3 → E3} {x : E3} {f0' f1' f2' : E3 →L[ℝ] ℝ}
    (h0 : HasFDerivAt (fun y => F y 0) f0' x) (h1 : HasFDerivAt (fun y => F y 1) f1' x)
    (h2 : HasFDerivAt (fun y => F y 2) f2' x) : DifferentiableAt ℝ F x :=
  differentiableAt_euclidean.2 (fun i => by
    fin_cases i
    exacts [h0.differentiableAt, h1.differentiableAt, h2.differentiableAt])

theorem fderiv_of_components {F : E3 → E3} {x : E3} {f0' f1' f2' : E3 →L[ℝ] ℝ}
    (h0 : HasFDerivAt (fun y => F y 0) f0' x) (h1 : HasFDerivAt (fun y => F y 1) f1' x)
    (h2 : HasFDerivAt (fun y => F y 2) f2' x) (v : E3) :
    fderiv ℝ F x v = !₂[f0' v, f1' v, f2' v] := by
  have hd := differentiableAt_of_components h0 h1 h2
  ext i
  fin_cases i
  · simpa using DFunLike.congr_fun ((hasFDerivAt_component hd 0).unique h0) v
  · simpa using DFunLike.congr_fun ((hasFDerivAt_component hd 1).unique h1) v
  · simpa using DFunLike.congr_fun ((hasFDerivAt_component hd 2).unique h2) v

/-- The quotient rule for real functions on `E3`. -/
theorem hasFDerivAt_div {f g : E3 → ℝ} {f' g' : E3 →L[ℝ] ℝ} {x : E3}
    (hf : HasFDerivAt f f' x) (hg : HasFDerivAt g g' x) (h0 : g x ≠ 0) :
    HasFDerivAt (fun y => f y / g y) ((g x)⁻¹ • f' - (f x / g x ^ 2) • g') x := by
  have hinv : HasFDerivAt (fun y => (g y)⁻¹) ((-(g x ^ 2)⁻¹) • g') x :=
    (hasDerivAt_inv h0).comp_hasFDerivAt x hg
  have h := hf.mul hinv
  have e : (f x • (-(g x ^ 2)⁻¹ • g') + (g x)⁻¹ • f') = ((g x)⁻¹ • f' - (f x / g x ^ 2) • g') := by
    refine ContinuousLinearMap.ext fun v => ?_
    simp
    field_simp
    ring
  rw [e] at h
  refine h.congr_of_eventuallyEq (Filter.Eventually.of_forall fun y => ?_)
  simp [div_eq_mul_inv]

/-- The product rule for the cross product. -/
theorem fderiv_cross {B u : E3 → E3} {p : E3} (hB : DifferentiableAt ℝ B p)
    (hu : DifferentiableAt ℝ u p) (v : E3) :
    fderiv ℝ (fun y => cross (B y) (u y)) p v =
      cross (fderiv ℝ B p v) (u p) + cross (B p) (fderiv ℝ u p v) := by
  have b := hasFDerivAt_component hB
  have c := hasFDerivAt_component hu
  have h0 : HasFDerivAt (fun y => cross (B y) (u y) 0) _ p := ((b 1).mul (c 2)).sub ((b 2).mul (c 1))
  have h1 : HasFDerivAt (fun y => cross (B y) (u y) 1) _ p := ((b 2).mul (c 0)).sub ((b 0).mul (c 2))
  have h2 : HasFDerivAt (fun y => cross (B y) (u y) 2) _ p := ((b 0).mul (c 1)).sub ((b 1).mul (c 0))
  rw [fderiv_of_components h0 h1 h2 v, cross_eq, cross_eq]
  ext i
  fin_cases i <;> simp <;> ring

/-- The form `β` through the product rule. -/
theorem beta_eq {B u : E3 → E3} {p : E3} (hB : DifferentiableAt ℝ B p) (hu : DifferentiableAt ℝ u p)
    (v w : E3) :
    beta B u p v w = inner ℝ (cross (fderiv ℝ B p v) (u p) + cross (B p) (fderiv ℝ u p v)) w := by
  rw [beta, fderiv_cross hB hu]

theorem sq_pos_of_ne_zero {v : E3} (hv : v ≠ 0) : 0 < v 0 ^ 2 + v 1 ^ 2 + v 2 ^ 2 := by
  by_contra h
  apply hv
  have hsum : v 0 ^ 2 + v 1 ^ 2 + v 2 ^ 2 = 0 := le_antisymm (not_lt.1 h) (by positivity)
  have h0 : v 0 ^ 2 = 0 := by nlinarith [sq_nonneg (v 0), sq_nonneg (v 1), sq_nonneg (v 2)]
  have h1 : v 1 ^ 2 = 0 := by nlinarith [sq_nonneg (v 0), sq_nonneg (v 1), sq_nonneg (v 2)]
  have h2 : v 2 ^ 2 = 0 := by nlinarith [sq_nonneg (v 0), sq_nonneg (v 1), sq_nonneg (v 2)]
  ext i
  fin_cases i
  · simpa using h0
  · simpa using h1
  · simpa using h2

/-! ### The unit circle -/

/-- The unit circle in the plane `z = 0`. -/
def circle (t : ℝ) : E3 := !₂[Real.cos t, Real.sin t, 0]

theorem hasDerivAt_circle (t : ℝ) : HasDerivAt circle !₂[-Real.sin t, Real.cos t, 0] t := by
  have h : HasDerivAt (fun t => ![Real.cos t, Real.sin t, 0]) ![-Real.sin t, Real.cos t, 0] t := by
    rw [hasDerivAt_pi]
    intro i
    fin_cases i
    · exact Real.hasDerivAt_cos t
    · exact Real.hasDerivAt_sin t
    · exact hasDerivAt_const t (0 : ℝ)
  exact (PiLp.hasFDerivAt_toLp (𝕜 := ℝ) 2 _).comp_hasDerivAt t h

theorem deriv_circle (t : ℝ) : deriv circle t = !₂[-Real.sin t, Real.cos t, 0] :=
  (hasDerivAt_circle t).deriv

theorem deriv_circle_ne_zero (t : ℝ) : deriv circle t ≠ 0 := by
  rw [deriv_circle]
  intro h
  have h0 := congrArg (fun v : E3 => v 0) h
  have h1 := congrArg (fun v : E3 => v 1) h
  simp at h0 h1
  have := Real.sin_sq_add_cos_sq t
  rw [h0, h1] at this
  norm_num at this

theorem circle_isClosedCurve : IsClosedCurve circle (2 * Real.pi) where
  period_pos := Real.two_pi_pos
  periodic := fun t => by simp [circle]
  contDiff := contDiff_euclidean.2 (fun i => by
    fin_cases i
    exacts [Real.contDiff_cos, Real.contDiff_sin, contDiff_const])
  injOn := by
    intro t1 h1 t2 h2 h
    have hc : Real.cos t1 = Real.cos t2 := by simpa [circle] using congrArg (fun v : E3 => v 0) h
    have hs : Real.sin t1 = Real.sin t2 := by simpa [circle] using congrArg (fun v : E3 => v 1) h
    have ha : (t1 : Real.Angle) = t2 := Real.Angle.cos_sin_inj (by simpa using hc) (by simpa using hs)
    obtain ⟨k, hk⟩ := Real.Angle.angle_eq_iff_two_pi_dvd_sub.1 ha
    have hpi := Real.pi_pos
    have hk1 : (k : ℝ) < 1 := by
      by_contra hcon
      have := mul_nonneg hpi.le (sub_nonneg.2 (not_lt.1 hcon))
      nlinarith [h1.1, h1.2, h2.1, h2.2]
    have hk2 : (-1 : ℝ) < k := by
      by_contra hcon
      have := mul_nonneg hpi.le (sub_nonneg.2 (not_lt.1 hcon))
      nlinarith [h1.1, h1.2, h2.1, h2.2]
    have hk0 : k = 0 := by
      have a : k < 1 := by exact_mod_cast hk1
      have b : -1 < k := by exact_mod_cast hk2
      omega
    rw [hk0] at hk
    simp at hk
    linarith
  deriv_ne_zero := deriv_circle_ne_zero

theorem mem_normalPlane_circle (t : ℝ) (v : E3) :
    v ∈ normalPlane circle t ↔ -Real.sin t * v 0 + Real.cos t * v 1 = 0 := by
  rw [normalPlane, tangentLine, Submodule.mem_orthogonal_singleton_iff_inner_right, deriv_circle, inner_eq]
  simp

/-! ### The complement of the `z`-axis, the rotation field `K` and the vacuum field `K/s` -/

/-- The complement of the `z`-axis. -/
def offAxis : Set E3 := {x | 0 < x 0 ^ 2 + x 1 ^ 2}

theorem isOpen_offAxis : IsOpen offAxis := isOpen_lt continuous_const (by fun_prop)

theorem circle_mem_offAxis (t : ℝ) : circle t ∈ offAxis := by
  simp [offAxis, circle]

theorem range_circle_subset : Set.range circle ⊆ offAxis := by
  rintro _ ⟨t, rfl⟩
  exact circle_mem_offAxis t

/-- The rotation field `K = (-y, x, 0)`. -/
def K (y : E3) : E3 := !₂[-(y 1), y 0, 0]

/-- The vacuum field `K/s`, `s = x² + y²`. -/
def Bvac (y : E3) : E3 := !₂[-(y 1) / (y 0 ^ 2 + y 1 ^ 2), y 0 / (y 0 ^ 2 + y 1 ^ 2), 0]

theorem K_deriv (x : E3) : DifferentiableAt ℝ K x ∧ ∀ v, fderiv ℝ K x v = !₂[-(v 1), v 0, 0] := by
  have h0 : HasFDerivAt (𝕜 := ℝ) (fun y => K y 0) _ x := (hasFDerivAt_coord x 1).neg
  have h1 : HasFDerivAt (𝕜 := ℝ) (fun y => K y 1) _ x := hasFDerivAt_coord x 0
  have h2 : HasFDerivAt (𝕜 := ℝ) (fun y => K y 2) _ x := hasFDerivAt_const (0 : ℝ) x
  refine ⟨differentiableAt_of_components h0 h1 h2, fun v => ?_⟩
  rw [fderiv_of_components h0 h1 h2 v]
  simp

theorem Bvac_deriv {x : E3} (hx : x ∈ offAxis) :
    DifferentiableAt ℝ Bvac x ∧ ∀ v, fderiv ℝ Bvac x v =
      !₂[(2 * x 0 * x 1 * v 0 + (x 1 ^ 2 - x 0 ^ 2) * v 1) / (x 0 ^ 2 + x 1 ^ 2) ^ 2,
        ((x 1 ^ 2 - x 0 ^ 2) * v 0 - 2 * x 0 * x 1 * v 1) / (x 0 ^ 2 + x 1 ^ 2) ^ 2, 0] := by
  have hne : x 0 ^ 2 + x 1 ^ 2 ≠ 0 := ne_of_gt hx
  have hs : HasFDerivAt (𝕜 := ℝ) (fun y : E3 => y 0 ^ 2 + y 1 ^ 2) _ x :=
    ((hasFDerivAt_coord x 0).pow 2).add ((hasFDerivAt_coord x 1).pow 2)
  have h0 : HasFDerivAt (𝕜 := ℝ) (fun y => Bvac y 0) _ x := hasFDerivAt_div (hasFDerivAt_coord x 1).neg hs hne
  have h1 : HasFDerivAt (𝕜 := ℝ) (fun y => Bvac y 1) _ x := hasFDerivAt_div (hasFDerivAt_coord x 0) hs hne
  have h2 : HasFDerivAt (𝕜 := ℝ) (fun y => Bvac y 2) _ x := hasFDerivAt_const (0 : ℝ) x
  refine ⟨differentiableAt_of_components h0 h1 h2, fun v => ?_⟩
  rw [fderiv_of_components h0 h1 h2 v]
  ext i
  fin_cases i <;> simp <;> field_simp <;> ring

theorem contDiff_K : ContDiff ℝ 1 K := contDiff_euclidean.2 fun i => by
  fin_cases i
  · show ContDiff ℝ 1 (fun y : E3 => -(y 1))
    fun_prop
  · show ContDiff ℝ 1 (fun y : E3 => y 0)
    fun_prop
  · exact contDiff_const

theorem contDiffOn_Bvac : ContDiffOn ℝ ∞ Bvac offAxis := by
  refine contDiffOn_euclidean.2 fun i => ?_
  have hs : ContDiffOn ℝ ∞ (fun y : E3 => y 0 ^ 2 + y 1 ^ 2) offAxis := by fun_prop
  fin_cases i
  · show ContDiffOn ℝ ∞ (fun y : E3 => -(y 1) / (y 0 ^ 2 + y 1 ^ 2)) offAxis
    exact (by fun_prop : ContDiffOn ℝ ∞ (fun y : E3 => -(y 1)) offAxis).div hs (fun y hy => ne_of_gt hy)
  · show ContDiffOn ℝ ∞ (fun y : E3 => y 0 / (y 0 ^ 2 + y 1 ^ 2)) offAxis
    exact (by fun_prop : ContDiffOn ℝ ∞ (fun y : E3 => y 0) offAxis).div hs (fun y hy => ne_of_gt hy)
  · exact contDiffOn_const

theorem curl_Bvac {x : E3} (hx : x ∈ offAxis) : curl Bvac x = 0 := by
  ext i
  fin_cases i <;> simp [curl, partialDeriv, (Bvac_deriv hx).2]

theorem divergence_Bvac {x : E3} (hx : x ∈ offAxis) : divergence Bvac x = 0 := by
  simp [divergence, partialDeriv, (Bvac_deriv hx).2, Fin.sum_univ_three]
  ring

theorem divergence_K (x : E3) : divergence K x = 0 := by
  simp [divergence, partialDeriv, (K_deriv x).2, Fin.sum_univ_three]

theorem Bvac_circle (t : ℝ) : Bvac (circle t) = deriv circle t := by
  rw [deriv_circle]
  ext i
  fin_cases i <;> simp [Bvac, circle]

theorem K_circle (t : ℝ) : K (circle t) = deriv circle t := by
  rw [deriv_circle]
  ext i
  fin_cases i <;> simp [K, circle]

/-! ### Checks of the conventions of `QS/Defs/Space.lean` -/

/-- The curl of the rotation field `(-y, x, 0)` is `(0, 0, 2)`: the sign and the indices of `curl`. -/
theorem curl_K (x : E3) : curl K x = !₂[0, 0, 2] := by
  ext i
  fin_cases i
  · simp [curl, partialDeriv, (K_deriv x).2]
  · simp [curl, partialDeriv, (K_deriv x).2]
  · simp [curl, partialDeriv, (K_deriv x).2]
    norm_num

/-- The divergence of the field `(x, y, z)` is `3`. -/
theorem divergence_id (x : E3) : divergence (fun y => y) x = 3 := by
  simp [divergence, partialDeriv]

/-- `e₀ × e₁ = e₂`: the orientation of `cross`. -/
theorem cross_single_zero_one :
    cross (EuclideanSpace.single 0 1) (EuclideanSpace.single 1 1) = EuclideanSpace.single 2 1 := by
  rw [cross_eq]
  ext i
  fin_cases i <;> simp

end

end QS.NWitness
