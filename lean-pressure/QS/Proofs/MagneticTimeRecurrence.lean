module

public import QS.Defs.MagneticTime
public import QS.Lib.MagneticTimeTaylor
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.ContDiff.Comp
import Mathlib.Analysis.InnerProductSpace.PiL2

/-! Lane M210. The magnetic Taylor recurrences of S6 lines 626–630 for companion 31.

With `bₙ = lieCoeff B n = (B·∇)ⁿ⁻¹B`, the time-Taylor coefficients of the flow are `aₙ = bₙ / n!`
and their Jacobian matrices are `Xₙ = jac B n`, `(Xₙ)_{ab} = ∂_b (aₙ)_a`. Formally
`DΦₜ = I + Σ tⁿ Xₙ`, and the two identities `det DΦₜ = 1` and
`skew((DΦₜ)ᵀ ∂ₜ DΦₜ) = skew(DB)` give, coefficient by coefficient:

* `trace_jac_rec` (R1, `n ≥ 1`): `tr Xₙ = −Σ_{0<i<n} σ₂(Xᵢ, Xₙ₋ᵢ) − Σ_{0<i,j, i+j<n} mixed(Xᵢ, Xⱼ, Xₙ₋ᵢ₋ⱼ)`.
* `skew_jac_rec` (R2, `n ≥ 2`): `n (Xₙ − Xₙᵀ) = −Σ_{0<i<n} (n−i) (XᵢᵀXₙ₋ᵢ − Xₙ₋ᵢᵀXᵢ)`.
* `lieCoeff_succ_apply` (R0): `aₙ₊₁ = Xₙ B / (n+1)` (S6 line 641), proved.

R1 uses only `div B = 0`; R2 uses the force balance through the transport of the vorticity
2-form. Both are checked exactly for `n ≤ 5` on an ABC field, a helical equilibrium with varying
pressure, and (R1 only) a divergence-free non-equilibrium (`swarm/M210/check_recurrences.py`). -/

public section

namespace QS.MagneticTime

open Set
open scoped Nat ContDiff

/-- Jacobian matrix of the Taylor coefficient `aₙ = bₙ / n!`: `jac B n y a b = ∂_b (aₙ)_a (y)`. -/
@[expose] noncomputable def jac (B : E3 → E3) (n : ℕ) (y : E3) (a b : Fin 3) : ℝ :=
  ((n ! : ℝ))⁻¹ * fderiv ℝ (lieCoeff B n) y (EuclideanSpace.single b 1) a

/-- The polarized second invariant `σ₂(X, Y) = (tr X · tr Y − tr(XY)) / 2`. -/
@[expose] noncomputable def sigma2 (X Y : Fin 3 → Fin 3 → ℝ) : ℝ :=
  ((∑ a, ∑ b, X a a * Y b b) - ∑ a, ∑ c, X a c * Y c a) / 2

/-- The mixed determinant with row 0 from `X`, row 1 from `Y`, row 2 from `Z`. Summed over all
ordered triples of indices adding to `n` it is the `tⁿ` coefficient of `det (Σ tᵏ Xₖ)`. -/
@[expose] def mixedDet (X Y Z : Fin 3 → Fin 3 → ℝ) : ℝ :=
  ∑ σ : Equiv.Perm (Fin 3), ((Equiv.Perm.sign σ : ℤ) : ℝ) * (X 0 (σ 0) * Y 1 (σ 1) * Z 2 (σ 2))

/-- **(R1) Determinant recurrence**, from `det DΦₜ = 1` (`div B = 0`), S6 lines 629–630. -/
theorem trace_jac_rec {U : Set E3} {B : E3 → E3} {p : E3 → ℝ} (h : IsScalarMHD U B p)
    {n : ℕ} (hn : 1 ≤ n) {y : E3} (hy : y ∈ U) :
    ∑ a, jac B n y a a =
      -(∑ i ∈ Finset.Ioo 0 n, sigma2 (jac B i y) (jac B (n - i) y)) -
        ∑ i ∈ Finset.Ioo 0 n, ∑ j ∈ Finset.Ioo 0 (n - i),
          mixedDet (jac B i y) (jac B j y) (jac B (n - i - j) y) := sorry

/-- **(R2) Skew recurrence**, from `skew((DΦₜ)ᵀ ∂ₜ DΦₜ) = skew(DB)` (force balance), S6 lines
624–630, weights `(n − i)/n ≤ 1`. -/
theorem skew_jac_rec {U : Set E3} {B : E3 → E3} {p : E3 → ℝ} (h : IsScalarMHD U B p)
    {n : ℕ} (hn : 2 ≤ n) {y : E3} (hy : y ∈ U) (a b : Fin 3) :
    (n : ℝ) * (jac B n y a b - jac B n y b a) =
      -∑ i ∈ Finset.Ioo 0 n, ((n - i : ℕ) : ℝ) *
        ∑ c, (jac B i y c a * jac B (n - i) y c b - jac B (n - i) y c a * jac B i y c b) := sorry

/-- **(R0)** `aₙ₊₁ = Xₙ B / (n + 1)`, componentwise (S6 line 641). -/
theorem lieCoeff_succ_apply (B : E3 → E3) (n : ℕ) (y : E3) (a : Fin 3) :
    (((n + 1)! : ℝ))⁻¹ * lieCoeff B (n + 1) y a =
      ((n + 1 : ℕ) : ℝ)⁻¹ * ∑ b, jac B n y a b * B y b := by
  have hB : B y = ∑ b, B y b • EuclideanSpace.single b (1 : ℝ) := by
    ext c
    simp [Pi.single_apply]
  rw [lieCoeff_succ]
  conv_lhs => rw [hB]
  simp only [map_sum, map_smul, jac]
  rw [WithLp.ofLp_sum, Finset.sum_apply, Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun b _ => ?_
  simp only [WithLp.ofLp_smul, Pi.smul_apply, smul_eq_mul]
  rw [Nat.factorial_succ]
  push_cast
  field_simp

/-- The entries of `Xₙ` are smooth on `U`. -/
theorem contDiffOn_jac {U : Set E3} {B : E3 → E3} (hU : IsOpen U) (hB : ContDiffOn ℝ ∞ B U)
    (n : ℕ) (a b : Fin 3) : ContDiffOn ℝ ∞ (fun y => jac B n y a b) U := by
  have h1 : ContDiffOn ℝ ∞ (fun y => fderiv ℝ (lieCoeff B n) y (EuclideanSpace.single b 1)) U :=
    ((contDiffOn_lieCoeff hU hB n).fderiv_of_isOpen hU (by simp)).clm_apply contDiffOn_const
  have h2 : ContDiffOn ℝ ∞
      (fun y => (fderiv ℝ (lieCoeff B n) y (EuclideanSpace.single b 1)) a) U :=
    ((EuclideanSpace.proj a : E3 →L[ℝ] ℝ).contDiff.comp_contDiffOn h1)
  exact contDiffOn_const.mul h2

/-- The components of `aₙ` are smooth on `U`. -/
theorem contDiffOn_lieCoeff_apply {U : Set E3} {B : E3 → E3} (hU : IsOpen U)
    (hB : ContDiffOn ℝ ∞ B U) (n : ℕ) (a : Fin 3) :
    ContDiffOn ℝ ∞ (fun y => lieCoeff B n y a) U :=
  (EuclideanSpace.proj a : E3 →L[ℝ] ℝ).contDiff.comp_contDiffOn (contDiffOn_lieCoeff hU hB n)

end QS.MagneticTime
