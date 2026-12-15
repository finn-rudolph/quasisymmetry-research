module

public import Mathlib.Analysis.Fourier.AddCircle
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.Calculus.Deriv.Shift
import Mathlib.Analysis.Calculus.IteratedDeriv.Lemmas
import Mathlib.Analysis.Complex.Circle

/-! Lane M250, companion 34 (`statements/ZeroPairingJoin.md`). Fourier decay from angular
derivatives, X155/continuation §4: "Two angular derivatives of the error and of the first
meridional derivatives of `f` give Fourier decay `|n|^{-2}`".

For a `2π`-periodic `C^k` function `g : ℝ → ℂ`, `|ĝ(n)| |n|^k = |(g^{(k)})^(n)|`, so
`|ĝ(n)| ≤ C / |n|^k` when `|g^{(k)}| ≤ C`. Applied to the rotating pullback
`φ ↦ Q_{-φ} v(T_φ x)` with (1), this bounds all modes `|n| ≥ F^{-τ'}` by `o(F)/n²` without the
angular polynomial; the polynomial (X155 §4) or X186's estimate is needed only below. General;
an input of the open `zeroJoin_high_modes`. -/

public section

namespace QS

open Complex Real Set

/-- One integration by parts over a period. -/
theorem fourierCoeffOn_two_pi_of_hasDerivAt {g g' : ℝ → ℂ} (hg : ∀ x, HasDerivAt g (g' x) x)
    (hg' : Continuous g') (hper : g (2 * π) = g 0) {n : ℤ} (hn : n ≠ 0) :
    fourierCoeffOn two_pi_pos g n * (I * n) = fourierCoeffOn two_pi_pos g' n := by
  have h := fourierCoeffOn_of_hasDerivAt two_pi_pos hn (fun x _ => hg x)
    (hg'.intervalIntegrable _ _)
  rw [h, hper, sub_self, mul_zero, zero_sub]
  have hn' : (n : ℂ) ≠ 0 := by exact_mod_cast hn
  have hπ : (π : ℂ) ≠ 0 := by exact_mod_cast pi_ne_zero
  push_cast
  field_simp
  ring_nf

/-- `|ĝ(n)| |n| = |ĝ'(n)|` for a periodic `C¹` function. -/
theorem norm_fourierCoeffOn_mul_abs {g : ℝ → ℂ} (hg : ContDiff ℝ 1 g)
    (hper : Function.Periodic g (2 * π)) {n : ℤ} (hn : n ≠ 0) :
    ‖fourierCoeffOn two_pi_pos g n‖ * |(n : ℝ)| = ‖fourierCoeffOn two_pi_pos (deriv g) n‖ := by
  have hd : Differentiable ℝ g := hg.differentiable one_ne_zero
  have h := fourierCoeffOn_two_pi_of_hasDerivAt (fun x => (hd x).hasDerivAt)
    (hg.continuous_deriv le_rfl) (by simpa using hper 0) hn
  rw [← h, norm_mul, norm_mul, norm_I, one_mul, Complex.norm_intCast]

/-- Derivatives of periodic functions are periodic. -/
theorem periodic_deriv {g : ℝ → ℂ} (hper : Function.Periodic g (2 * π)) :
    Function.Periodic (deriv g) (2 * π) := by
  intro x
  have : (fun y => g (y + 2 * π)) = g := funext hper
  rw [← deriv_comp_add_const, this]

/-- **`|ĝ(n)| |n|^k = |(g^{(k)})^(n)|`** for a periodic `C^k` function. -/
theorem norm_fourierCoeffOn_mul_pow {n : ℤ} (hn : n ≠ 0) :
    ∀ (k : ℕ) (g : ℝ → ℂ), ContDiff ℝ k g → Function.Periodic g (2 * π) →
      ‖fourierCoeffOn two_pi_pos g n‖ * |(n : ℝ)| ^ k =
        ‖fourierCoeffOn two_pi_pos (iteratedDeriv k g) n‖ := by
  intro k
  induction k with
  | zero => intro g _ _; simp
  | succ k ih =>
    intro g hg hper
    have hg1 : ContDiff ℝ 1 g := hg.of_le (by exact_mod_cast Nat.le_add_left 1 k)
    have hgd : ContDiff ℝ k (deriv g) := (contDiff_succ_iff_deriv.1 hg).2.2
    rw [iteratedDeriv_succ', ← ih (deriv g) hgd (periodic_deriv hper),
      ← norm_fourierCoeffOn_mul_abs hg1 hper hn, pow_succ]
    ring

/-- A coefficient is bounded by a bound of the function on one period. -/
theorem norm_fourierCoeffOn_le {h : ℝ → ℂ} {C : ℝ} (hC : ∀ x ∈ Icc 0 (2 * π), ‖h x‖ ≤ C)
    (n : ℤ) : ‖fourierCoeffOn two_pi_pos h n‖ ≤ C := by
  rw [fourierCoeffOn_eq_integral, norm_smul, sub_zero]
  have hb := intervalIntegral.norm_integral_le_of_norm_le_const (a := 0) (b := 2 * π) (C := C)
    (f := fun x => fourier (-n) (x : AddCircle (2 * π)) • h x) fun x hx => by
      rw [uIoc_of_le two_pi_pos.le] at hx
      rw [norm_smul, fourier_apply, Circle.norm_coe, one_mul]
      exact hC x (Ioc_subset_Icc_self hx)
  rw [sub_zero, abs_of_pos two_pi_pos] at hb
  have hpos : (0 : ℝ) < 1 / (2 * π) := by positivity
  rw [Real.norm_of_nonneg hpos.le]
  calc 1 / (2 * π) * ‖∫ x in (0 : ℝ)..2 * π, fourier (-n) (x : AddCircle (2 * π)) • h x‖
      ≤ 1 / (2 * π) * (C * (2 * π)) := mul_le_mul_of_nonneg_left hb hpos.le
    _ = C := by field_simp

/-- **Fourier decay.** `|ĝ(n)| ≤ C / |n|^k` for a periodic `C^k` function with `|g^{(k)}| ≤ C`. -/
theorem norm_fourierCoeffOn_le_div_pow {g : ℝ → ℂ} {k : ℕ} (hg : ContDiff ℝ k g)
    (hper : Function.Periodic g (2 * π)) {C : ℝ}
    (hC : ∀ x ∈ Icc 0 (2 * π), ‖iteratedDeriv k g x‖ ≤ C) {n : ℤ} (hn : n ≠ 0) :
    ‖fourierCoeffOn two_pi_pos g n‖ ≤ C / |(n : ℝ)| ^ k := by
  have hpos : 0 < |(n : ℝ)| ^ k := pow_pos (abs_pos.2 (by exact_mod_cast hn)) k
  rw [le_div_iff₀ hpos, norm_fourierCoeffOn_mul_pow hn k g hg hper]
  exact norm_fourierCoeffOn_le hC n

end QS
