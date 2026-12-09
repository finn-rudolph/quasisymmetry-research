module

public import QS.Defs.Pairs
public import QS.Proofs.AxisData_lemmas
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.FDeriv.Pow
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Analysis.Calculus.ContDiff.WithLp
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

/-! The fields of the witnesses of `QS.Bridge` and `QS.QZero` (`lean/statements/Bridge.md`, `QZero.md`,
Witnesses): the axisymmetric vacuum fields `B_ν = ∇(φ + ν z log R)` on the complement of the `z`-axis, with
`u = (-y, x, 0)`. They form a C^∞ pair along the unit circle; in the frame (inward normal, vertical vector) the
circle has `K = 1` and `Q = -i ν/2`. For `ν = 0` this is the toroidal field `K/s` of `QS.N_witness_pair`. -/

@[expose] public section

namespace QS.AxisWitness

open NWitness TStar

open scoped ContDiff ComplexConjugate

noncomputable section

/-- `B_ν = ∇(φ + ν z log R) = ((-y + ν x z)/s, (x + ν y z)/s, (ν/2) log s)`, `s = x² + y²`. -/
def Bnu (ν : ℝ) (y : E3) : E3 :=
  !₂[(-(y 1) + ν * (y 0 * y 2)) / (y 0 ^ 2 + y 1 ^ 2), (y 0 + ν * (y 1 * y 2)) / (y 0 ^ 2 + y 1 ^ 2),
    ν / 2 * Real.log (y 0 ^ 2 + y 1 ^ 2)]

theorem Bnu_deriv (ν : ℝ) {x : E3} (hx : x ∈ offAxis) :
    DifferentiableAt ℝ (Bnu ν) x ∧ ∀ v, fderiv ℝ (Bnu ν) x v =
      !₂[((-(v 1) + ν * (v 0 * x 2 + x 0 * v 2)) * (x 0 ^ 2 + x 1 ^ 2)
            - (-(x 1) + ν * (x 0 * x 2)) * (2 * x 0 * v 0 + 2 * x 1 * v 1)) / (x 0 ^ 2 + x 1 ^ 2) ^ 2,
        ((v 0 + ν * (v 1 * x 2 + x 1 * v 2)) * (x 0 ^ 2 + x 1 ^ 2)
            - (x 0 + ν * (x 1 * x 2)) * (2 * x 0 * v 0 + 2 * x 1 * v 1)) / (x 0 ^ 2 + x 1 ^ 2) ^ 2,
        ν * (x 0 * v 0 + x 1 * v 1) / (x 0 ^ 2 + x 1 ^ 2)] := by
  have hne : x 0 ^ 2 + x 1 ^ 2 ≠ 0 := ne_of_gt hx
  have c := hasFDerivAt_coord x
  have hs : HasFDerivAt (𝕜 := ℝ) (fun y : E3 => y 0 ^ 2 + y 1 ^ 2) _ x := ((c 0).pow 2).add ((c 1).pow 2)
  have h0 : HasFDerivAt (𝕜 := ℝ) (fun y => Bnu ν y 0) _ x :=
    hasFDerivAt_div ((c 1).neg.add (((c 0).mul (c 2)).const_mul ν)) hs hne
  have h1 : HasFDerivAt (𝕜 := ℝ) (fun y => Bnu ν y 1) _ x :=
    hasFDerivAt_div ((c 0).add (((c 1).mul (c 2)).const_mul ν)) hs hne
  have h2 : HasFDerivAt (𝕜 := ℝ) (fun y => Bnu ν y 2) _ x :=
    ((Real.hasDerivAt_log hne).comp_hasFDerivAt x hs).const_mul (ν / 2)
  refine ⟨differentiableAt_of_components h0 h1 h2, fun v => ?_⟩
  rw [fderiv_of_components h0 h1 h2 v]
  ext i
  fin_cases i <;> simp <;> field_simp <;> ring

theorem contDiffOn_Bnu (ν : ℝ) : ContDiffOn ℝ ∞ (Bnu ν) offAxis := by
  refine contDiffOn_euclidean.2 fun i => ?_
  have hs : ContDiffOn ℝ ∞ (fun y : E3 => y 0 ^ 2 + y 1 ^ 2) offAxis := by fun_prop
  fin_cases i
  · show ContDiffOn ℝ ∞ (fun y : E3 => (-(y 1) + ν * (y 0 * y 2)) / (y 0 ^ 2 + y 1 ^ 2)) offAxis
    exact (by fun_prop : ContDiffOn ℝ ∞ (fun y : E3 => -(y 1) + ν * (y 0 * y 2)) offAxis).div hs
      (fun y hy => ne_of_gt hy)
  · show ContDiffOn ℝ ∞ (fun y : E3 => (y 0 + ν * (y 1 * y 2)) / (y 0 ^ 2 + y 1 ^ 2)) offAxis
    exact (by fun_prop : ContDiffOn ℝ ∞ (fun y : E3 => y 0 + ν * (y 1 * y 2)) offAxis).div hs
      (fun y hy => ne_of_gt hy)
  · show ContDiffOn ℝ ∞ (fun y : E3 => ν / 2 * Real.log (y 0 ^ 2 + y 1 ^ 2)) offAxis
    exact contDiffOn_const.mul (hs.log (fun y hy => ne_of_gt hy))

theorem curl_Bnu (ν : ℝ) {x : E3} (hx : x ∈ offAxis) : curl (Bnu ν) x = 0 := by
  have hne : x 0 ^ 2 + x 1 ^ 2 ≠ 0 := ne_of_gt hx
  ext i
  fin_cases i <;> simp [curl, partialDeriv, (Bnu_deriv ν hx).2] <;> field_simp <;> ring

theorem divergence_Bnu (ν : ℝ) {x : E3} (hx : x ∈ offAxis) : divergence (Bnu ν) x = 0 := by
  have hne : x 0 ^ 2 + x 1 ^ 2 ≠ 0 := ne_of_gt hx
  simp [divergence, partialDeriv, (Bnu_deriv ν hx).2, Fin.sum_univ_three]
  field_simp
  ring

theorem bracket_K_Bnu (ν : ℝ) {x : E3} (hx : x ∈ offAxis) : VectorField.lieBracket ℝ K (Bnu ν) x = 0 := by
  have hne : x 0 ^ 2 + x 1 ^ 2 ≠ 0 := ne_of_gt hx
  rw [VectorField.lieBracket, (Bnu_deriv ν hx).2, (K_deriv x).2]
  ext i
  fin_cases i
  · simp [K, Bnu]
    field_simp
    ring
  · simp [K, Bnu]
    field_simp
    ring
  · simp [K, Bnu]
    left
    right
    ring

theorem inner_K_Bnu (ν : ℝ) {x : E3} (hx : x ∈ offAxis) : inner ℝ (K x) (Bnu ν x) = 1 := by
  have hne : x 0 ^ 2 + x 1 ^ 2 ≠ 0 := ne_of_gt hx
  rw [inner_eq]
  simp [K, Bnu]
  field_simp
  ring

theorem Bnu_circle (ν t : ℝ) : Bnu ν (circle t) = deriv circle t := by
  rw [deriv_circle]
  ext i
  fin_cases i <;> simp [Bnu, circle]

/-- `(B_ν, K)` is a C^∞ pair along the unit circle. -/
theorem isPair_Bnu (ν : ℝ) : IsPair ∞ circle offAxis (Bnu ν) K where
  one_le := by simp
  isOpen := isOpen_offAxis
  curve_subset := range_circle_subset
  contDiffOn_B := contDiffOn_Bnu ν
  contDiffOn_u := contDiff_K.contDiffOn
  curl_B := fun _ hx => curl_Bnu ν hx
  div_B := fun _ hx => divergence_Bnu ν hx
  div_u := fun x _ => divergence_K x
  bracket := fun _ hx => bracket_K_Bnu ν hx
  inner_eq_one := fun _ hx => inner_K_Bnu ν hx
  B_ne_zero := fun t => by rw [Bnu_circle]; exact deriv_circle_ne_zero t
  B_tangent := fun t => by rw [Bnu_circle]; exact Submodule.mem_span_singleton_self _
  u_parallel := fun t => by rw [K_circle, Bnu_circle]; exact Submodule.mem_span_singleton_self _

/-- The quadrupole of `B_ν` along the unit circle, in the frame (inward normal, vertical vector), is `-i ν/2`. -/
theorem quadrupole_Bnu (ν s : ℝ) : quadrupole (Bnu ν) circle inward (fun _ => ez) s = ⟨0, -ν / 2⟩ := by
  have hp := circle_mem_offAxis s
  have hcs := Real.cos_sq_add_sin_sq s
  rw [quadrupole]
  simp only [(Bnu_deriv ν hp).2, inner_eq]
  apply Complex.ext
  · simp [circle, inward, ez]
    ring
  · simp [circle, inward, ez]
    linear_combination (-ν / 2) * hcs

/-- The frame quotient along a curve with `K = 1` and a constant quadrupole `q`. -/
theorem frameQuotient_of_const {B : E3 → E3} {σ e₁ e₂ : ℝ → E3} {q : ℂ}
    (hK : ∀ s, complexCurvature σ e₁ e₂ s = 1) (hQ : ∀ s, quadrupole B σ e₁ e₂ s = q) (s : ℝ) :
    frameQuotient B σ e₁ e₂ s = chartPoint 1 1 (2 * q) q (conj q) 0 0 0 0 := by
  have hK' : complexCurvature σ e₁ e₂ = fun _ => 1 := funext hK
  have hQ' : quadrupole B σ e₁ e₂ = fun _ => q := funext hQ
  have hg : axisG B σ e₁ e₂ s = 2 * q := by simp [axisG, hK', hQ']
  simp [frameQuotient, hg, hK', hQ']


/-! ### The axis data of `B₁ = ∇(φ + z log R)` -/

theorem quadrupole_B1 (s : ℝ) : quadrupole (Bnu 1) circle inward (fun _ => ez) s = -Complex.I / 2 := by
  rw [quadrupole_Bnu]
  apply Complex.ext <;> simp

/-- The frame quotient of `B₁` along the unit circle is the point `(1, -i/2, i/2, -i, 0, 0, 0)`. -/
theorem frameQuotient_B1 (s : ℝ) :
    frameQuotient (Bnu 1) circle inward (fun _ => ez) s Coord.t = 1 ∧
      frameQuotient (Bnu 1) circle inward (fun _ => ez) s Coord.c = -Complex.I / 2 ∧
      frameQuotient (Bnu 1) circle inward (fun _ => ez) s Coord.d = Complex.I / 2 ∧
      frameQuotient (Bnu 1) circle inward (fun _ => ez) s Coord.a = -Complex.I ∧
      frameQuotient (Bnu 1) circle inward (fun _ => ez) s Coord.u = 0 ∧
      frameQuotient (Bnu 1) circle inward (fun _ => ez) s Coord.v = 0 ∧
      frameQuotient (Bnu 1) circle inward (fun _ => ez) s Coord.eta = 0 := by
  have hP := frameQuotient_of_const (B := Bnu 1) complexCurvature_circle quadrupole_B1 s
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simp [hP, chartPoint]
  · simp [hP, chartPoint]
  · simp [hP, chartPoint, Complex.conj_ofNat]
  · simp [hP, chartPoint]
    ring
  · simp [hP, chartPoint]
  · simp [hP, chartPoint]
  · simp [hP, chartPoint]

/-- The frame quotient of `B₁` along the unit circle is a point of the chart. -/
theorem isChartPoint_B1 (s : ℝ) :
    ∃ φ : ChartRing →ₐ[ℂ] ℂ, IsChartPoint φ (frameQuotient (Bnu 1) circle inward (fun _ => ez) s) := by
  obtain ⟨ht, hc, hd, -⟩ := frameQuotient_B1 s
  apply isChartPoint_exists
  intro j
  fin_cases j
  · simp [position, ht]
  · simp [position, hc]
  · simp [position, hd]

end

end QS.AxisWitness
