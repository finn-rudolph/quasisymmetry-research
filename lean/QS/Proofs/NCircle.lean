module

public import QS.Defs.Pairs
import Mathlib.Analysis.Calculus.ContDiff.WithLp
import Mathlib.Analysis.Calculus.FDeriv.WithLp
import Mathlib.Analysis.Calculus.FDeriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! The three witnesses share the circle and the fields B = K/s + a w and u = K + b w
from `statements/N.md`. Their divergence, curl and bracket follow by differentiating
one field with a variable rotation multiplier. The normal form at parameter zero
has sign a − b. -/

namespace QS.CircleExample

open scoped ContDiff
open Real

private def vec (x y z : ℝ) : E3 := WithLp.toLp 2 ![x, y, z]

private theorem inner_xyz (v w : E3) :
    inner ℝ v w = v 0 * w 0 + v 1 * w 1 + v 2 * w 2 := by
  rw [EuclideanSpace.inner_eq_star_dotProduct]
  simp [dotProduct, Fin.sum_univ_three, mul_comm, add_assoc]

private noncomputable def point (t : ℝ) : E3 := vec (cos t) (sin t) 0
private noncomputable def velocity (t : ℝ) : E3 := vec (-sin t) (cos t) 0

private theorem point_deriv (t : ℝ) : deriv point t = velocity t := by
  have h : HasDerivAt (fun r : ℝ ↦ ![cos r, sin r, (0 : ℝ)]) ![-sin t, cos t, 0] t := by
    apply hasDerivAt_pi.mpr
    intro i
    fin_cases i
    · exact hasDerivAt_cos t
    · exact hasDerivAt_sin t
    · exact hasDerivAt_const t 0
  exact ((PiLp.hasFDerivAt_toLp (𝕜 := ℝ) 2 _).comp_hasDerivAt t h).deriv

private theorem velocity_ne (t : ℝ) : velocity t ≠ 0 := by
  intro heq
  have hs : -sin t = 0 := congrArg (fun v : E3 ↦ v 0) heq
  have hc : cos t = 0 := congrArg (fun v : E3 ↦ v 1) heq
  nlinarith [sin_sq_add_cos_sq t]

public noncomputable def circle : ClosedCurve where
  point := point
  period := 2 * π
  period_pos := two_pi_pos
  periodic := by
    intro t
    simp [point]
  embedded := by
    intro x ⟨hx, hx'⟩ y ⟨hy, hy'⟩ heq
    have hc : cos x = cos y := congrArg (fun v : E3 ↦ v 0) heq
    have hs : sin x = sin y := congrArg (fun v : E3 ↦ v 1) heq
    apply sub_eq_zero.mp
    apply (cos_eq_one_iff_of_lt_of_lt (by linarith : -(2 * π) < x - y) (by linarith)).mp
    rw [cos_sub, hc, hs]
    nlinarith [sin_sq_add_cos_sq y]
  contDiff := by
    apply (contDiff_piLp 2).mpr
    intro i
    fin_cases i
    · exact contDiff_cos
    · exact contDiff_sin
    · exact contDiff_const
  regular t := point_deriv t ▸ velocity_ne t

private theorem dvec {f g h : E3 → ℝ} {df dg dh : E3 →L[ℝ] ℝ} {p : E3}
    (hf : HasFDerivAt f df p) (hg : HasFDerivAt g dg p) (hh : HasFDerivAt h dh p) (v : E3) :
    fderiv ℝ (fun q ↦ vec (f q) (g q) (h q)) p v = vec (df v) (dg v) (dh v) := by
  let d : E3 →L[ℝ] (Fin 3 → ℝ) := ContinuousLinearMap.pi fun i ↦ ![df, dg, dh] i
  have hu : HasFDerivAt (fun q ↦ ![f q, g q, h q]) d p := by
    apply hasFDerivAt_pi.mpr
    intro i
    fin_cases i
    · exact hf
    · exact hg
    · exact hh
  have hv := ((PiLp.hasFDerivAt_toLp (𝕜 := ℝ) 2 _).comp p hu).fderiv
  apply Eq.trans (congrArg (fun L : E3 →L[ℝ] E3 ↦ L v) hv)
  ext i
  fin_cases i <;> rfl

private def radiusSq (p : E3) : ℝ := p 0 ^ 2 + p 1 ^ 2

public def domain : Set E3 := {p | 0 < radiusSq p}

private noncomputable def invRadiusSq (p : E3) : ℝ := (radiusSq p)⁻¹

/-- The rotation field times f, plus a times the divergence-free meridional perturbation. -/
private noncomputable def field (f : E3 → ℝ) (a : ℝ) (p : E3) : E3 :=
  vec (-p 1 * f p + a * (p 0 * p 2))
      ( p 0 * f p + a * (p 1 * p 2))
      (a * (1 - radiusSq p - p 2 ^ 2))

public noncomputable def magnetic : ℝ → E3 → E3 := field invRadiusSq
public noncomputable def generator : ℝ → E3 → E3 := field (fun _ ↦ 1)

private def dRadiusSq (p v : E3) : ℝ := 2 * (p 0 * v 0 + p 1 * v 1)

/-- The two scalar arguments are the values of the multiplier f and its derivative in v. -/
private noncomputable def dField (p v : E3) (f df a : ℝ) : E3 :=
  vec (-v 1 * f - p 1 * df + a * (v 0 * p 2 + p 0 * v 2))
      ( v 0 * f + p 0 * df + a * (v 1 * p 2 + p 1 * v 2))
      (a * (-dRadiusSq p v - 2 * p 2 * v 2))

private theorem derivative_field {f : E3 → ℝ} {df : E3 →L[ℝ] ℝ} {p : E3}
    (hf : HasFDerivAt f df p) (v : E3) (a : ℝ) :
    fderiv ℝ (field f a) p v = dField p v (f p) (df v) a := by
  have hx := PiLp.hasFDerivAt_apply (𝕜 := ℝ) 2 p 0
  have hy := PiLp.hasFDerivAt_apply (𝕜 := ℝ) 2 p 1
  have hz := PiLp.hasFDerivAt_apply (𝕜 := ℝ) 2 p 2
  have hs := (hx.pow 2).add (hy.pow 2)
  have hq := ((hasFDerivAt_const (𝕜 := ℝ) (1 : ℝ) p).sub hs).sub (hz.pow 2)
  unfold field
  apply (dvec ((hy.neg.mul hf).add ((hx.mul hz).const_mul a))
    ((hx.mul hf).add ((hy.mul hz).const_mul a)) (hq.const_mul a) v).trans
  unfold dField dRadiusSq
  congr 1 <;> simp <;> first | (left; ring) | ring

private theorem derivative_magnetic (a : ℝ) {p : E3} (hp : p ∈ domain) (v : E3) :
    fderiv ℝ (magnetic a) p v =
      dField p v (invRadiusSq p) (-dRadiusSq p v / radiusSq p ^ 2) a := by
  have h := ((PiLp.hasFDerivAt_apply (𝕜 := ℝ) 2 p 0).pow 2).add
    ((PiLp.hasFDerivAt_apply (𝕜 := ℝ) 2 p 1).pow 2)
  have hi := (hasDerivAt_inv (ne_of_gt (show 0 < radiusSq p from hp))).comp_hasFDerivAt p h
  apply (derivative_field hi v a).trans
  congr 1
  simp [dRadiusSq, radiusSq, div_eq_mul_inv]
  ring

private theorem derivative_generator (a : ℝ) (p v : E3) :
    fderiv ℝ (generator a) p v = dField p v 1 0 a :=
  derivative_field (hasFDerivAt_const (𝕜 := ℝ) (1 : ℝ) p) v a

private theorem radiusSq_point (t : ℝ) : radiusSq (point t) = 1 := by
  exact cos_sq_add_sin_sq t

private theorem field_at_circle (f : E3 → ℝ) (a t : ℝ) (hf : f (point t) = 1) :
    field f a (point t) = velocity t := by
  unfold field
  rw [hf, radiusSq_point]
  simp [point, velocity, vec]

private theorem open_domain : IsOpen domain := by
  apply isOpen_lt continuous_const
  unfold radiusSq
  fun_prop

private theorem regular_field (f : E3 → ℝ) (a : ℝ) (k : ℕ∞ω) (hf : ContDiffOn ℝ k f domain) :
    ContDiffOn ℝ k (field f a) domain := by
  apply (contDiffOn_piLp 2).mpr
  intro i
  fin_cases i <;> dsimp [field, vec, radiusSq] <;> fun_prop

private theorem regular_magnetic (a : ℝ) : ContDiffOn ℝ ∞ (magnetic a) domain := by
  apply regular_field
  apply ContDiffOn.inv
  · unfold radiusSq
    fun_prop
  · intro x hx
    exact ne_of_gt hx

private theorem div_magnetic (a : ℝ) {p : E3} (hp : p ∈ domain) :
    E3.div (magnetic a) p = 0 := by
  simp [E3.div, E3.partialCoord, Fin.sum_univ_three, derivative_magnetic a hp, dField, dRadiusSq,
    vec, PiLp.single_apply]
  ring

private theorem div_generator (b : ℝ) (p : E3) : E3.div (generator b) p = 0 := by
  simp [E3.div, E3.partialCoord, Fin.sum_univ_three, derivative_generator, dField, dRadiusSq,
    vec, PiLp.single_apply]
  ring

private theorem curl_magnetic (a : ℝ) {p : E3} (hp : p ∈ domain) :
    E3.curl (magnetic a) p = vec (-3 * a * p 1) (3 * a * p 0) 0 := by
  have hs : radiusSq p ≠ 0 := ne_of_gt hp
  ext i
  fin_cases i <;>
    simp [E3.curl, E3.partialCoord, derivative_magnetic a hp, dField, dRadiusSq, vec,
      invRadiusSq] <;> field_simp [hs] <;> (try unfold radiusSq) <;> ring

private theorem bracket (a b : ℝ) {p : E3} (hp : p ∈ domain) :
    VectorField.lieBracket ℝ (generator b) (magnetic a) p =
      vec (2 * b * p 1 * p 2 / radiusSq p) (-2 * b * p 0 * p 2 / radiusSq p) 0 := by
  have hs : radiusSq p ≠ 0 := ne_of_gt hp
  unfold VectorField.lieBracket
  rw [derivative_magnetic a hp, derivative_generator]
  ext i
  fin_cases i <;>
    simp [dField, dRadiusSq, generator, magnetic, field, vec, invRadiusSq] <;>
    field_simp [hs] <;> unfold radiusSq <;> ring

private theorem unit_inner (a b : ℝ) (hab : a * b = 0) {p : E3} (hp : p ∈ domain) :
    inner ℝ (generator b p) (magnetic a p) = 1 := by
  have hs : radiusSq p ≠ 0 := ne_of_gt hp
  rcases mul_eq_zero.mp hab with rfl | rfl <;>
    simp [inner_xyz, generator, magnetic, field, vec, invRadiusSq] <;>
    field_simp [hs] <;> unfold radiusSq <;> ring

private theorem regular_generator (b : ℝ) : ContDiffOn ℝ 1 (generator b) domain :=
  regular_field _ _ _ contDiffOn_const

public theorem conditions (a b : ℝ) (hab : a * b = 0) :
    PairConditions ∞ circle domain (magnetic a) (generator b) := by
  have hB (t : ℝ) : magnetic a (point t) = velocity t :=
    field_at_circle _ a t (by simp [invRadiusSq, radiusSq_point])
  have hu (t : ℝ) : generator b (point t) = velocity t := field_at_circle _ b t rfl
  refine ⟨by simp, open_domain, ?_, regular_magnetic a, regular_generator b,
    fun p hp ↦ div_magnetic a hp, fun p _ ↦ div_generator b p, fun p hp ↦ unit_inner a b hab hp,
    fun t ↦ (hB t) ▸ velocity_ne t, ?_, ?_⟩
  · rintro _ ⟨t, rfl⟩
    change 0 < radiusSq (point t)
    simp [radiusSq_point]
  · intro t
    change magnetic a (point t) ∈ Submodule.span ℝ {deriv point t}
    rw [hB, point_deriv]
    exact Submodule.mem_span_singleton_self _
  · intro t
    refine ⟨1, ?_⟩
    change generator b (point t) = 1 • magnetic a (point t)
    rw [hB, hu, one_smul]

private theorem derivative_cross {B u : E3 → E3} {p : E3} (hB : DifferentiableAt ℝ B p)
    (hu : DifferentiableAt ℝ u p) (v : E3) :
    fderiv ℝ (fun x ↦ E3.cross (B x) (u x)) p v =
      E3.cross (fderiv ℝ B p v) (u p) + E3.cross (B p) (fderiv ℝ u p v) := by
  have db (i : Fin 3) := (PiLp.hasFDerivAt_apply (𝕜 := ℝ) 2 (B p) i).comp p hB.hasFDerivAt
  have du (i : Fin 3) := (PiLp.hasFDerivAt_apply (𝕜 := ℝ) 2 (u p) i).comp p hu.hasFDerivAt
  have entry (i j : Fin 3) := ((db i).mul (du j)).sub ((db j).mul (du i))
  apply (dvec (entry 1 2) (entry 2 0) (entry 0 1) v).trans
  ext i
  fin_cases i <;> simp [vec, E3.cross, cross_apply] <;> ring

private theorem beta_at_zero (a b : ℝ) (v : E3) :
    axisBeta (magnetic a) (generator b) (circle.point 0) v v =
      (a - b) * (2 * v 0 ^ 2 + v 2 ^ 2) := by
  let p := circle.point 0
  have hp : p ∈ domain := by
    change 0 < radiusSq (point 0)
    simp [radiusSq_point]
  have hB := ((regular_magnetic a).differentiableOn (by simp)).differentiableAt
    (open_domain.mem_nhds hp)
  have hu := (regular_generator b).differentiableOn_one.differentiableAt (open_domain.mem_nhds hp)
  unfold axisBeta
  rw [derivative_cross hB hu, derivative_magnetic a hp, derivative_generator]
  simp [inner_xyz, E3.cross, cross_apply, dField, dRadiusSq, magnetic, generator, field,
    invRadiusSq, radiusSq, p, circle, point, vec]
  ring

private theorem normal_quadratic_pos {v : E3} (hn : v ∈ circle.normalPlane 0)
    (hv : v ≠ 0) : 0 < 2 * v 0 ^ 2 + v 2 ^ 2 := by
  have hn' := Submodule.mem_orthogonal_singleton_iff_inner_right.mp hn
  change inner ℝ (deriv point 0) v = 0 at hn'
  rw [point_deriv] at hn'
  have hy : v 1 = 0 := by simpa [inner_xyz, velocity, vec] using hn'
  have hxz : v 0 ≠ 0 ∨ v 2 ≠ 0 := by
    by_contra! h
    apply hv
    ext i
    fin_cases i
    · exact h.1
    · exact hy
    · exact h.2
  rcases hxz with h | h <;> positivity

public theorem elliptic (a b : ℝ) (h : a ≠ b) :
    EllipticAt circle (magnetic a) (generator b) 0 := by
  rcases lt_or_gt_of_ne h with hlt | hgt
  · right
    intro v hn hv
    rw [beta_at_zero]
    exact mul_neg_of_neg_of_pos (sub_neg.mpr hlt) (normal_quadratic_pos hn hv)
  · left
    intro v hn hv
    rw [beta_at_zero]
    exact mul_pos (sub_pos.mpr hgt) (normal_quadratic_pos hn hv)

public theorem vacuum : ∀ p ∈ domain, E3.curl (magnetic 0) p = 0 := by
  intro p hp
  rw [curl_magnetic 0 hp]
  ext i
  fin_cases i <;> simp [vec]

public theorem commute (a : ℝ) : ∀ p ∈ domain,
    VectorField.lieBracket ℝ (generator 0) (magnetic a) p = 0 := by
  intro p hp
  rw [bracket a 0 hp]
  ext i
  fin_cases i <;> simp [vec]

public theorem curl_nonzero : ∃ p ∈ domain, E3.curl (magnetic 1) p ≠ 0 := by
  let p := vec 1 0 0
  have hp : p ∈ domain := by norm_num [domain, radiusSq, p, vec]
  refine ⟨p, hp, ?_⟩
  rw [curl_magnetic 1 hp]
  intro heq
  have h := congrArg (fun v : E3 ↦ v 1) heq
  norm_num [p, vec] at h

public theorem bracket_nonzero : ∃ p ∈ domain,
    VectorField.lieBracket ℝ (generator 1) (magnetic 0) p ≠ 0 := by
  let p := vec 1 0 1
  have hp : p ∈ domain := by norm_num [domain, radiusSq, p, vec]
  refine ⟨p, hp, ?_⟩
  rw [bracket 0 1 hp]
  intro heq
  have h := congrArg (fun v : E3 ↦ v 1) heq
  norm_num [radiusSq, p, vec] at h

end QS.CircleExample
