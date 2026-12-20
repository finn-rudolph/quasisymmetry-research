module

public import QS.Lib.DoubleSeries
public import Mathlib.Analysis.Calculus.Deriv.Basic
import Mathlib.Analysis.Calculus.SmoothSeries
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Normed.Group.InfiniteSum
import Mathlib.Analysis.Normed.Field.Basic

/-! Sums of double series (`QS.DS.eval`): absolute convergence under the weight |t|ʲ|s|ᵏ
(`zw`), evaluation of Cauchy products, Cauchy powers and formal substitutions, termwise
derivatives, and analyticity of the sum (M324). -/

@[expose] public section

open scoped ENNReal NNReal

namespace QS

namespace DS

open Finset

variable {F G H : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F] [NormedAddCommGroup G]
  [NormedSpace ℝ G] [NormedAddCommGroup H] [NormedSpace ℝ H]

noncomputable section

/-- The weight |t|ʲ|s|ᵏ of evaluation at z = (t, s). -/
def zw (z : ℝ × ℝ) (m : ℕ × ℕ) : ℝ≥0∞ := ‖z.1‖ₑ ^ m.1 * ‖z.2‖ₑ ^ m.2

/-- The isotropic weight rʲ⁺ᵏ. -/
def rw' (r : ℝ≥0) (m : ℕ × ℕ) : ℝ≥0∞ := (r : ℝ≥0∞) ^ (m.1 + m.2)

end

theorem zw_mul (z : ℝ × ℝ) (m₁ m₂ : ℕ × ℕ) : zw z (m₁ + m₂) ≤ zw z m₁ * zw z m₂ :=
  le_of_eq (by simp only [zw, Prod.fst_add, Prod.snd_add, pow_add]; ring)

theorem zw_zero (z : ℝ × ℝ) : zw z 0 ≤ 1 := by simp [zw]

theorem enorm_term (z : ℝ × ℝ) (f : ℕ × ℕ → F) (m : ℕ × ℕ) :
    ‖(z.1 ^ m.1 * z.2 ^ m.2) • f m‖ₑ = zw z m * ‖f m‖ₑ := by
  rw [eNorm_smul, eNorm_mul, eNorm_pow, eNorm_pow]
  rfl

theorem summable_eval [CompleteSpace F] {z : ℝ × ℝ} {f : ℕ × ℕ → F} (h : wnorm (zw z) f < ∞) :
    Summable (fun m : ℕ × ℕ => (z.1 ^ m.1 * z.2 ^ m.2) • f m) :=
  Summable.of_eNorm (by simp_rw [enorm_term]; exact h.ne)

theorem enorm_eval_le [CompleteSpace F] {z : ℝ × ℝ} {f : ℕ × ℕ → F} (h : wnorm (zw z) f < ∞) :
    ‖eval f z‖ₑ ≤ wnorm (zw z) f := by
  unfold eval wnorm
  simp_rw [← enorm_term]
  exact eNorm_tsum_le_tsum_eNorm

theorem eval_add [CompleteSpace F] {z : ℝ × ℝ} {f g : ℕ × ℕ → F} (hf : wnorm (zw z) f < ∞)
    (hg : wnorm (zw z) g < ∞) : eval (f + g) z = eval f z + eval g z := by
  unfold eval
  simp_rw [Pi.add_apply, smul_add]
  exact (summable_eval hf).tsum_add (summable_eval hg)

/-- Absolutely convergent sums over ℕ × ℕ × ℕ × ℕ regroup along antidiagonals. -/
theorem tsum_antidiagonal_eq [CompleteSpace F] (Φ : ℕ × ℕ → ℕ × ℕ → F)
    (h : ∑' m₁ : ℕ × ℕ, ∑' m₂ : ℕ × ℕ, ‖Φ m₁ m₂‖ₑ < ∞) :
    ∑' m : ℕ × ℕ, ∑ p ∈ antidiagonal m, Φ p.1 p.2 = ∑' m₁ : ℕ × ℕ, ∑' m₂ : ℕ × ℕ, Φ m₁ m₂ :=
  sorry

/-- The sum of a Cauchy product is the product of the sums. -/
theorem eval_conv [CompleteSpace F] [CompleteSpace G] [CompleteSpace H] {z : ℝ × ℝ}
    (β : F →L[ℝ] G →L[ℝ] H) {f : ℕ × ℕ → F} {g : ℕ × ℕ → G} (hf : wnorm (zw z) f < ∞)
    (hg : wnorm (zw z) g < ∞) : eval (conv β f g) z = β (eval f z) (eval g z) := sorry

/-- The sum of a Cauchy power is the multilinear map at the sum. -/
theorem eval_mpow [CompleteSpace F] [CompleteSpace G] {z : ℝ × ℝ} {x : ℕ × ℕ → F}
    (hx : wnorm (zw z) x < ∞) (n : ℕ) (φ : ContinuousMultilinearMap ℝ (fun _ : Fin n => F) G) :
    eval (mpow n φ x) z = φ (fun _ => eval x z) := sorry

/-- The sum of a formal substitution, for a series without constant term. -/
theorem eval_subst [CompleteSpace F] [CompleteSpace G] {z : ℝ × ℝ} {x : ℕ × ℕ → F}
    (hx0 : x 0 = 0) (hx : wnorm (zw z) x < ∞) {p : FormalMultilinearSeries ℝ F G}
    (hp : ∑' n, ‖p n‖ₑ * wnorm (zw z) x ^ n < ∞) :
    HasSum (fun n => p n (fun _ => eval x z)) (eval (subst p x) z) := sorry

theorem zw_le_rw' {z : ℝ × ℝ} {ρ : ℝ≥0} (ht : ‖z.1‖ₑ ≤ ρ) (hs : ‖z.2‖ₑ ≤ ρ) (m : ℕ × ℕ) :
    zw z m ≤ rw' ρ m := by
  unfold zw rw'
  rw [pow_add]
  gcongr

/-- The formal s-derivative converges on every smaller square. -/
theorem wnorm_ds_lt {r ρ : ℝ≥0} (hρ : ρ < r) {f : ℕ × ℕ → F} (hf : wnorm (rw' r) f < ∞) :
    wnorm (rw' ρ) (ds f) < ∞ := sorry

/-- Termwise differentiation in s. -/
theorem hasDerivAt_eval_snd [CompleteSpace F] {r : ℝ≥0} {f : ℕ × ℕ → F}
    (hf : wnorm (rw' r) f < ∞) {t s : ℝ} (ht : |t| < r) (hs : |s| < r) :
    HasDerivAt (fun s => eval f (t, s)) (eval (ds f) (t, s)) s := sorry

/-- Termwise differentiation in t. -/
theorem hasDerivAt_eval_fst [CompleteSpace F] {r : ℝ≥0} {f : ℕ × ℕ → F}
    (hf : wnorm (rw' r) f < ∞) {t s : ℝ} (ht : |t| < r) (hs : |s| < r) :
    HasDerivAt (fun t => eval f (t, s)) (eval (dt f) (t, s)) t := sorry

/-- The sum of a double series converging at radius r is analytic on the square of side r. -/
theorem analyticAt_eval [CompleteSpace F] {r : ℝ≥0} {f : ℕ × ℕ → F}
    (hf : wnorm (rw' r) f < ∞) {t s : ℝ} (ht : |t| < r) (hs : |s| < r) :
    AnalyticAt ℝ (eval f) (t, s) := sorry

end DS

end QS
