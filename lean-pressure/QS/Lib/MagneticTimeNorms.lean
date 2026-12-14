module

public import QS.Defs.Space
public import Mathlib.Analysis.Calculus.ContDiff.Defs
public import Mathlib.Analysis.Calculus.FDeriv.Basic
public import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.Calculus.ContDiff.Operations

/-! Lane M210. The analysis interface for companion 31 (plan, "Magnetic time without Schauder
estimates"): a scale of seminorms `N r` on smooth functions near the concentric cubes
`Q(x₀, r)`, `R/2 ≤ r ≤ R`, with

* the algebra property `N r (f g) ≤ K N r f N r g`,
* a supremum bound on `ball x₀ (R/2)`,
* monotonicity in `r`,
* the interior div–curl estimate with one power of radius loss:
  `‖Dv‖_r ≤ K (‖div v‖_{r+δ} + ‖Dv − Dvᵀ‖_{r+δ} + δ⁻¹ ‖v‖_{r+δ})`, summed over components.

The intended instance is `N r f = Σ_{|β| ≤ 6} ‖∂^β f‖_{L²(Q(x₀, r))}` on a closed cube `Q(x₀, R) ⊆ U`.
Then the algebra and supremum bounds follow from the one-dimensional bound
`|h| ≤ |mean h| + ∫|h'|` iterated in three coordinates, and the div–curl estimate from
`‖Dw‖₂² = ‖div w‖₂² + ‖curl w‖₂²` for `w = χ ∂^β v` with a cutoff `χ`, `|Dχ| ≤ C/δ`.
`exists_normScale` states this; it is the open analysis input. The `L²` identity behind the div–curl
field is proved in `QS/Lib/MagneticTimeDivCurl.lean` (`integral_divCurl`). -/

public section

namespace QS.MagneticTime

open Set Metric
open scoped ContDiff

/-- **Interface for the analysis lanes.** `N r` is a seminorm on functions smooth on `U` that
only sees values on `U`, with the algebra, supremum, monotonicity and div–curl properties for
`R/2 ≤ r ≤ R` and one constant `K`. Components: `v y a`; partial derivatives:
`∂_b v_a (y) = fderiv ℝ v y (single b 1) a`. -/
structure NormScale (U : Set E3) (x₀ : E3) (R K : ℝ) (N : ℝ → (E3 → ℝ) → ℝ) : Prop where
  nonneg : ∀ r f, 0 ≤ N r f
  congr : ∀ r f g, EqOn f g U → N r f = N r g
  mono : ∀ r r' f, R / 2 ≤ r → r ≤ r' → r' ≤ R → ContDiffOn ℝ ∞ f U → N r f ≤ N r' f
  add : ∀ r f g, ContDiffOn ℝ ∞ f U → ContDiffOn ℝ ∞ g U → N r (f + g) ≤ N r f + N r g
  smul : ∀ r (c : ℝ) f, ContDiffOn ℝ ∞ f U → N r (c • f) ≤ |c| * N r f
  mul : ∀ r f g, R / 2 ≤ r → r ≤ R → ContDiffOn ℝ ∞ f U → ContDiffOn ℝ ∞ g U →
    N r (f * g) ≤ K * N r f * N r g
  sup : ∀ f, ContDiffOn ℝ ∞ f U → ∀ y ∈ ball x₀ (R / 2), |f y| ≤ K * N (R / 2) f
  divCurl : ∀ r δ (v : E3 → E3), R / 2 ≤ r → 0 < δ → r + δ ≤ R → ContDiffOn ℝ ∞ v U →
    ∑ a : Fin 3, ∑ b : Fin 3, N r (fun y => fderiv ℝ v y (EuclideanSpace.single b 1) a) ≤
      K * (N (r + δ) (fun y => ∑ a : Fin 3, fderiv ℝ v y (EuclideanSpace.single a 1) a) +
        ∑ a : Fin 3, ∑ b : Fin 3, N (r + δ) (fun y => fderiv ℝ v y (EuclideanSpace.single b 1) a -
          fderiv ℝ v y (EuclideanSpace.single a 1) b) +
        δ⁻¹ * ∑ a : Fin 3, N (r + δ) (fun y => v y a))

/-- **Open analysis lemma** (H⁶ norms on cubes; see the module docstring). -/
theorem exists_normScale {U : Set E3} (hU : IsOpen U) {x₀ : E3} (hx₀ : x₀ ∈ U) :
    ∃ R K : ℝ, ∃ N : ℝ → (E3 → ℝ) → ℝ, 0 < R ∧ 0 ≤ K ∧ NormScale U x₀ R K N := sorry

namespace NormScale

variable {U : Set E3} {x₀ : E3} {R K : ℝ} {N : ℝ → (E3 → ℝ) → ℝ}

theorem zero_le (hN : NormScale U x₀ R K N) (r : ℝ) : N r (fun _ => 0) ≤ 0 := by
  have h := hN.smul r 0 (fun _ => (0 : ℝ)) contDiffOn_const
  simp only [abs_zero, zero_mul] at h
  convert h using 2
  ext y
  simp

theorem cmul_le (hN : NormScale U x₀ R K N) (r c : ℝ) {f : E3 → ℝ} (hf : ContDiffOn ℝ ∞ f U) :
    N r (fun y => c * f y) ≤ |c| * N r f :=
  hN.smul r c f hf

theorem neg_le (hN : NormScale U x₀ R K N) (r : ℝ) {f : E3 → ℝ} (hf : ContDiffOn ℝ ∞ f U) :
    N r (fun y => -f y) ≤ N r f := by
  have h := hN.cmul_le r (-1) hf
  simp only [abs_neg, abs_one, one_mul, neg_one_mul] at h
  exact h

theorem add_le (hN : NormScale U x₀ R K N) (r : ℝ) {f g : E3 → ℝ} (hf : ContDiffOn ℝ ∞ f U)
    (hg : ContDiffOn ℝ ∞ g U) : N r (fun y => f y + g y) ≤ N r f + N r g :=
  hN.add r f g hf hg

theorem sub_le (hN : NormScale U x₀ R K N) (r : ℝ) {f g : E3 → ℝ} (hf : ContDiffOn ℝ ∞ f U)
    (hg : ContDiffOn ℝ ∞ g U) : N r (fun y => f y - g y) ≤ N r f + N r g := by
  have h1 := hN.add_le r hf hg.neg
  have h2 := hN.neg_le r hg
  simp only [← sub_eq_add_neg] at h1
  linarith

theorem sum_le (hN : NormScale U x₀ R K N) (r : ℝ) {ι : Type*} (s : Finset ι)
    {f : ι → E3 → ℝ} (hf : ∀ i ∈ s, ContDiffOn ℝ ∞ (f i) U) :
    N r (fun y => ∑ i ∈ s, f i y) ≤ ∑ i ∈ s, N r (f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using hN.zero_le r
  | insert i s hi ih =>
    simp only [Finset.sum_insert hi]
    have hfi := hf i (Finset.mem_insert_self i s)
    have hfs : ∀ j ∈ s, ContDiffOn ℝ ∞ (f j) U := fun j hj => hf j (Finset.mem_insert_of_mem hj)
    have hsum : ContDiffOn ℝ ∞ (fun y => ∑ j ∈ s, f j y) U := ContDiffOn.sum hfs
    exact (hN.add_le r hfi hsum).trans (by linarith [ih hfs])

theorem mul_le (hN : NormScale U x₀ R K N) {r : ℝ} (hr1 : R / 2 ≤ r) (hr2 : r ≤ R)
    {f g : E3 → ℝ} (hf : ContDiffOn ℝ ∞ f U) (hg : ContDiffOn ℝ ∞ g U) :
    N r (fun y => f y * g y) ≤ K * N r f * N r g :=
  hN.mul r f g hr1 hr2 hf hg

theorem mul3_le (hN : NormScale U x₀ R K N) (hK : 0 ≤ K) {r : ℝ} (hr1 : R / 2 ≤ r) (hr2 : r ≤ R)
    {f g h : E3 → ℝ} (hf : ContDiffOn ℝ ∞ f U) (hg : ContDiffOn ℝ ∞ g U)
    (hh : ContDiffOn ℝ ∞ h U) :
    N r (fun y => f y * g y * h y) ≤ K * K * N r f * N r g * N r h := by
  have h1 := hN.mul_le hr1 hr2 (hf.mul hg) hh
  have h2 := hN.mul_le hr1 hr2 hf hg
  have := hN.nonneg r h
  calc N r (fun y => f y * g y * h y) ≤ K * N r (fun y => f y * g y) * N r h := h1
    _ ≤ K * (K * N r f * N r g) * N r h := by gcongr
    _ = K * K * N r f * N r g * N r h := by ring

end NormScale

end QS.MagneticTime
