module

public import QS.Proofs.ZeroJoinDifference
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.IteratedDeriv.Lemmas
public import Mathlib.Analysis.SpecialFunctions.Pow.Real

/-! Lane M250, companion 34 (`statements/ZeroPairingJoin.md`). The one-variable core of the
interpolation estimate (1) of X155/continuation §1:
`‖v‖_{C^j(D_ε)} ≤ C_{j,τ} F^{1-τ}`, proved there by "interpolating the Taylor polynomial of
degree `m - 1` on a grid of mesh `F^{1/m}`, using bounded derivatives of order `m`".

Here, on an interval: if `|g| ≤ F` and `|g^{(m)}| ≤ C`, then for every step `h > 0` and
`i ≤ m`, `|g^{(m-i)}| ≤ K_i (F h^{-(m-i)} + C h^i)` at distance `i m h` from the right end.
The proof is the `j`-th forward difference with step `h`, which is `2^j`-bounded by `F` and
equals `h^j g^{(j)}` up to `j h^{j+1} sup |g^{(j+1)}|`, used downwards from `j = m`. With
`h = F^{1/m}` this is `|g^{(j)}| ≤ K (F + C) F^{-j/m}`-free form `O(F^{1-j/m})`, which is (1)
for `m` large. It is general (no hypothesis of the problem) and is an input of the two open
mode lemmas in `ZeroJoinEstimates` (not of the proved zero mode, which only needs
`Dv → 0` near the leaf). -/

public section

namespace QS

open Set Finset

/-- The `j`-th forward difference is at most `2^j` times a bound at the `j + 1` nodes. -/
theorem abs_fwdDiff_iterate_le {g : ℝ → ℝ} {j : ℕ} {x d F : ℝ}
    (hF : ∀ k ≤ j, |g (x + k * d)| ≤ F) : |(fwdDiff d)^[j] g x| ≤ 2 ^ j * F := by
  rw [fwdDiff_iter_eq_sum_shift]
  calc |∑ i ∈ range (j + 1), ((-1 : ℤ) ^ (j - i) * (j.choose i : ℤ)) • g (x + i • d)|
      ≤ ∑ i ∈ range (j + 1), |((-1 : ℤ) ^ (j - i) * (j.choose i : ℤ)) • g (x + i • d)| :=
        abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ range (j + 1), (j.choose i : ℝ) * F := by
        refine sum_le_sum fun i hi => ?_
        rw [zsmul_eq_mul, nsmul_eq_mul]
        push_cast
        rw [abs_mul, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul, Nat.abs_cast]
        exact mul_le_mul_of_nonneg_left (hF i (Nat.lt_succ_iff.1 (mem_range.1 hi)))
          (Nat.cast_nonneg _)
    _ = 2 ^ j * F := by
        rw [← sum_mul]
        congr 1
        exact_mod_cast Nat.sum_range_choose j

/-- One-sided step: `(g^{(j)}(y) - D j h) h^j ≤ 2^j F`. -/
theorem iteratedDeriv_sub_mul_pow_le {g : ℝ → ℝ} {j : ℕ} (hg : ContDiff ℝ (j + 1) g)
    {y h F D : ℝ} (hh : 0 ≤ h)
    (hD : ∀ z ∈ Icc y (y + j * h), |iteratedDeriv (j + 1) g z| ≤ D)
    (hF : ∀ k ≤ j, |g (y + k * h)| ≤ F) :
    (iteratedDeriv j g y - D * (j * h)) * h ^ j ≤ 2 ^ j * F := by
  have hgj : ContDiff ℝ j g := hg.of_le (by exact_mod_cast Nat.le_succ j)
  have hGd : Differentiable ℝ (iteratedDeriv j g) := hg.differentiable_iteratedDeriv' j
  have hjh : 0 ≤ (j : ℝ) * h := mul_nonneg (Nat.cast_nonneg j) hh
  have hmv := norm_image_sub_le_of_norm_deriv_le_segment' (f := iteratedDeriv j g)
    (f' := iteratedDeriv (j + 1) g) (C := D) (a := y) (b := y + j * h)
    (fun z _ => by
      rw [iteratedDeriv_succ]
      exact (hGd z).hasDerivAt.hasDerivWithinAt)
    (fun z hz => by rw [Real.norm_eq_abs]; exact hD z (Ico_subset_Icc_self hz))
  have hlow : ∀ z ∈ Icc y (y + j * h), iteratedDeriv j g y - D * (j * h) ≤
      iteratedDeriv j g z := by
    intro z hz
    have h1 := hmv z hz
    rw [Real.norm_eq_abs] at h1
    have hD0 : 0 ≤ D := (abs_nonneg _).trans (hD y ⟨le_rfl, by linarith⟩)
    have h2 : D * (z - y) ≤ D * (j * h) := mul_le_mul_of_nonneg_left (by linarith [hz.2]) hD0
    linarith [neg_abs_le (iteratedDeriv j g z - iteratedDeriv j g y)]
  have h1 := le_fwdDiff_iterate hh j g _ y hgj hlow
  exact h1.trans ((le_abs_self _).trans (abs_fwdDiff_iterate_le hF))

/-- **Interpolation step.** `|g^{(j)}(y)| h^j ≤ 2^j F + D j h · h^j` when `|g| ≤ F` at the
nodes `y + k h` and `|g^{(j+1)}| ≤ D` on `[y, y + j h]`. -/
theorem abs_iteratedDeriv_mul_pow_le {g : ℝ → ℝ} {j : ℕ} (hg : ContDiff ℝ (j + 1) g)
    {y h F D : ℝ} (hh : 0 ≤ h)
    (hD : ∀ z ∈ Icc y (y + j * h), |iteratedDeriv (j + 1) g z| ≤ D)
    (hF : ∀ k ≤ j, |g (y + k * h)| ≤ F) :
    |iteratedDeriv j g y| * h ^ j ≤ 2 ^ j * F + D * (j * h) * h ^ j := by
  have hp := iteratedDeriv_sub_mul_pow_le hg hh hD hF
  have hn := iteratedDeriv_sub_mul_pow_le (g := -g) hg.neg hh
    (fun z hz => by rw [iteratedDeriv_neg, abs_neg]; exact hD z hz)
    (fun k hk => by rw [Pi.neg_apply, abs_neg]; exact hF k hk)
  rw [iteratedDeriv_neg] at hn
  have hhj : 0 ≤ h ^ j := pow_nonneg hh j
  rcases le_total 0 (iteratedDeriv j g y) with hpos | hneg
  · rw [abs_of_nonneg hpos]; nlinarith
  · rw [abs_of_nonpos hneg]; nlinarith

/-- The constants of the interpolation estimate: `K₀ = 1`, `K_{i+1} = 2^m + m K_i`. -/
def interpConst (m : ℕ) : ℕ → ℝ
  | 0 => 1
  | i + 1 => 2 ^ m + m * interpConst m i

theorem interpConst_nonneg (m i : ℕ) : 0 ≤ interpConst m i := by
  induction i with
  | zero => simp [interpConst]
  | succ i ih => simp only [interpConst]; positivity

/-- **Interpolation estimate (one variable).** If `|g| ≤ F` and `|g^{(m)}| ≤ C` on `[a, b]`,
then for every step `h > 0` and `i ≤ m`,
`|g^{(m-i)}(y)| ≤ K_i (F / h^{m-i} + C h^i)` for `y ∈ [a, b - i m h]`. -/
theorem abs_iteratedDeriv_le_interp {m : ℕ} {g : ℝ → ℝ} (hg : ContDiff ℝ m g) {a b F C h : ℝ}
    (hh : 0 < h) (hF : ∀ y ∈ Icc a b, |g y| ≤ F)
    (hC : ∀ y ∈ Icc a b, |iteratedDeriv m g y| ≤ C) :
    ∀ i ≤ m, ∀ y ∈ Icc a (b - i * m * h),
      |iteratedDeriv (m - i) g y| ≤ interpConst m i * (F / h ^ (m - i) + C * h ^ i) := by
  intro i
  induction i with
  | zero =>
    intro _ y hy
    have hy' : y ∈ Icc a b := ⟨hy.1, by simpa using hy.2⟩
    have hF0 : 0 ≤ F := (abs_nonneg _).trans (hF y hy')
    simp only [Nat.sub_zero, interpConst, pow_zero, mul_one, one_mul]
    have : 0 ≤ F / h ^ m := by positivity
    linarith [hC y hy']
  | succ i ih =>
    intro hi y hy
    obtain ⟨j, hj1, hj2⟩ : ∃ j, m - (i + 1) = j ∧ m - i = j + 1 := ⟨m - (i + 1), rfl, by omega⟩
    have hjm : j + 1 ≤ m := by omega
    have hjmR : (j : ℝ) ≤ m := by exact_mod_cast (show j ≤ m by omega)
    rw [hj1]
    have him : 0 ≤ (i : ℝ) * m * h := by positivity
    have hy2 : y + j * h ≤ b - i * m * h := by
      have := hy.2
      push_cast at this
      nlinarith
    have hyb : y ∈ Icc a b := ⟨hy.1, by nlinarith [hy.2]⟩
    have hF0 : 0 ≤ F := (abs_nonneg _).trans (hF y hyb)
    have hC0 : 0 ≤ C := (abs_nonneg _).trans (hC y hyb)
    set D := interpConst m i * (F / h ^ (j + 1) + C * h ^ i) with hDdef
    have hstep := abs_iteratedDeriv_mul_pow_le (g := g) (j := j) (y := y) (h := h) (F := F)
      (D := D) (hg.of_le (by exact_mod_cast hjm)) hh.le
      (fun z hz => by
        have := ih (by omega) z ⟨by linarith [hz.1, hy.1], by linarith [hz.2]⟩
        rwa [hj2] at this)
      (fun k hk => hF _ ⟨by
          have : 0 ≤ (k : ℝ) * h := by positivity
          linarith [hy.1], by
          have : (k : ℝ) * h ≤ j * h :=
            mul_le_mul_of_nonneg_right (by exact_mod_cast hk) hh.le
          linarith⟩)
    have hhj : 0 < h ^ j := pow_pos hh j
    -- divide by `h^j`
    set u := F / h ^ j with hudef
    set w := C * h ^ (i + 1) with hwdef
    have hu : 0 ≤ u := by positivity
    have hw : 0 ≤ w := by positivity
    have hDh : D * h = interpConst m i * (u + w) := by
      rw [hDdef, hudef, hwdef, pow_succ, pow_succ]
      field_simp
    have hK := interpConst_nonneg m i
    have hbound : |iteratedDeriv j g y| ≤ 2 ^ j * u + j * (interpConst m i * (u + w)) := by
      rw [← hDh]
      have : |iteratedDeriv j g y| * h ^ j ≤ (2 ^ j * u + j * (D * h)) * h ^ j := by
        have e : (2 ^ j * u + j * (D * h)) * h ^ j = 2 ^ j * F + D * (j * h) * h ^ j := by
          rw [hudef]; field_simp
        rw [e]; exact hstep
      exact le_of_mul_le_mul_right this hhj
    have h2j : (2 : ℝ) ^ j ≤ 2 ^ m := pow_le_pow_right₀ (by norm_num) (by omega)
    calc |iteratedDeriv j g y| ≤ 2 ^ j * u + j * (interpConst m i * (u + w)) := hbound
      _ ≤ 2 ^ m * (u + w) + m * (interpConst m i * (u + w)) := by
          have hX : 0 ≤ interpConst m i * (u + w) := by positivity
          have e1 : (2 : ℝ) ^ j * u ≤ 2 ^ m * u := mul_le_mul_of_nonneg_right h2j hu
          have e2 : (0 : ℝ) ≤ 2 ^ m * w := by positivity
          have e3 : (j : ℝ) * (interpConst m i * (u + w)) ≤ m * (interpConst m i * (u + w)) :=
            mul_le_mul_of_nonneg_right hjmR hX
          linarith
      _ = interpConst m (i + 1) * (u + w) := by simp only [interpConst]; ring

/-- **Interpolation estimate, reflected.** The same bound for `y ∈ [a + i m h, b]`, using the
grid to the left ("including at either boundary", X155 §1). -/
theorem abs_iteratedDeriv_le_interp_left {m : ℕ} {g : ℝ → ℝ} (hg : ContDiff ℝ m g)
    {a b F C h : ℝ} (hh : 0 < h) (hF : ∀ y ∈ Icc a b, |g y| ≤ F)
    (hC : ∀ y ∈ Icc a b, |iteratedDeriv m g y| ≤ C) :
    ∀ i ≤ m, ∀ y ∈ Icc (a + i * m * h) b,
      |iteratedDeriv (m - i) g y| ≤ interpConst m i * (F / h ^ (m - i) + C * h ^ i) := by
  have hg' : ContDiff ℝ m fun x => g (-x) := hg.comp contDiff_neg
  have habs : ∀ n z, |iteratedDeriv n (fun x => g (-x)) z| = |iteratedDeriv n g (-z)| := by
    intro n z
    rw [iteratedDeriv_comp_neg, smul_eq_mul, abs_mul, abs_pow, abs_neg, abs_one, one_pow,
      one_mul]
  have H := abs_iteratedDeriv_le_interp (a := -b) (b := -a) (F := F) (C := C) hg' hh
    (fun y hy => hF (-y) ⟨by linarith [hy.2], by linarith [hy.1]⟩)
    (fun y hy => by rw [habs]; exact hC (-y) ⟨by linarith [hy.2], by linarith [hy.1]⟩)
  intro i hi y hy
  have := H i hi (-y) ⟨by linarith [hy.2], by linarith [hy.1]⟩
  rwa [habs, neg_neg] at this

/-- **Interpolation estimate (1), one variable.** With mesh `h = F^{1/m}`:
`|g^{(m-i)}| ≤ K_i (1 + C) F^{i/m}` on `[a, b - i m F^{1/m}]`. For `j = m - i` this is
`O(F^{1 - j/m})`, i.e. `O(F^{1-τ})` for `m ≥ j/τ`. -/
theorem abs_iteratedDeriv_le_rpow {m : ℕ} (hm : 0 < m) {g : ℝ → ℝ} (hg : ContDiff ℝ m g)
    {a b F C : ℝ} (hF0 : 0 < F) (hF : ∀ y ∈ Icc a b, |g y| ≤ F)
    (hC : ∀ y ∈ Icc a b, |iteratedDeriv m g y| ≤ C) :
    ∀ i ≤ m, ∀ y ∈ Icc a (b - i * m * F ^ (1 / m : ℝ)),
      |iteratedDeriv (m - i) g y| ≤ interpConst m i * (1 + C) * F ^ ((i : ℝ) / m) := by
  intro i hi y hy
  have hh : 0 < F ^ (1 / m : ℝ) := Real.rpow_pos_of_pos hF0 _
  have H := abs_iteratedDeriv_le_interp hg hh hF hC i hi y hy
  have hmR : (m : ℝ) ≠ 0 := by exact_mod_cast hm.ne'
  have hpow : ∀ n : ℕ, (F ^ (1 / m : ℝ)) ^ n = F ^ ((n : ℝ) / m) := by
    intro n
    rw [← Real.rpow_mul_natCast hF0.le]
    congr 1
    field_simp
  have hdiv : F / (F ^ (1 / m : ℝ)) ^ (m - i) = F ^ ((i : ℝ) / m) := by
    have hexp : (i : ℝ) / m + ((m - i : ℕ) : ℝ) / m = 1 := by
      rw [Nat.cast_sub hi]; field_simp; ring
    rw [hpow, div_eq_iff (Real.rpow_pos_of_pos hF0 _).ne', ← Real.rpow_add hF0, hexp,
      Real.rpow_one]
  rw [hdiv, hpow] at H
  calc |iteratedDeriv (m - i) g y|
      ≤ interpConst m i * (F ^ ((i : ℝ) / m) + C * F ^ ((i : ℝ) / m)) := H
    _ = interpConst m i * (1 + C) * F ^ ((i : ℝ) / m) := by ring

end QS
