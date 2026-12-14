module

public import Mathlib.Algebra.BigOperators.Intervals
public import Mathlib.Analysis.PSeries
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.Complex.ExponentialBounds

/-! Lane M210. Elementary estimates for the majorant `mₙ ≤ ε Lⁿ / n²` of companion 31 (plan,
"Magnetic time without Schauder estimates"; general, not about this project).

* `sum_conv_le`: `Σ_{0<i<n} 1/(i² (n−i)²) ≤ 16/n²` (split at `n/2`).
* `sum_conv3_le`: `Σ_{0<i,j, i+j<n} 1/(i² j² (n−i−j)²) ≤ 256/n²`.
* `pow_le_six_mul`: `Dᵐ ≤ 6 (D − D/n)ᵐ` for `m ≤ n`, `n ≥ 2`: the radius loss `δ = (R−r)/n`. -/

public section

namespace QS.MagneticTime

open Finset

private theorem term_le (n i : ℕ) (hi : i ∈ Ioo 0 n) :
    ((i : ℝ) ^ 2)⁻¹ * (((n - i : ℕ) : ℝ) ^ 2)⁻¹ ≤
      4 / (n : ℝ) ^ 2 * (((i : ℝ) ^ 2)⁻¹ + (((n - i : ℕ) : ℝ) ^ 2)⁻¹) := by
  rw [mem_Ioo] at hi
  have hn : (0 : ℝ) < n := by exact_mod_cast (hi.1.trans hi.2)
  have hi0 : (0 : ℝ) < i := by exact_mod_cast hi.1
  have hj0 : (0 : ℝ) < ((n - i : ℕ) : ℝ) := by exact_mod_cast Nat.sub_pos_of_lt hi.2
  have hsum : (i : ℝ) + ((n - i : ℕ) : ℝ) = n := by
    rw [Nat.cast_sub hi.2.le]; ring
  have hA : 0 < ((i : ℝ) ^ 2)⁻¹ := by positivity
  have hB : 0 < (((n - i : ℕ) : ℝ) ^ 2)⁻¹ := by positivity
  rcases le_total (2 * (i : ℝ)) n with h | h
  · -- `n - i ≥ n/2`
    have hj : (n : ℝ) / 2 ≤ ((n - i : ℕ) : ℝ) := by linarith
    have : (((n - i : ℕ) : ℝ) ^ 2)⁻¹ ≤ 4 / (n : ℝ) ^ 2 := by
      rw [inv_le_comm₀ (by positivity) (by positivity)]
      calc (4 / (n : ℝ) ^ 2)⁻¹ = ((n : ℝ) / 2) ^ 2 := by field_simp; ring
        _ ≤ ((n - i : ℕ) : ℝ) ^ 2 := by gcongr
    calc ((i : ℝ) ^ 2)⁻¹ * (((n - i : ℕ) : ℝ) ^ 2)⁻¹ ≤ ((i : ℝ) ^ 2)⁻¹ * (4 / (n : ℝ) ^ 2) := by
          gcongr
      _ ≤ 4 / (n : ℝ) ^ 2 * (((i : ℝ) ^ 2)⁻¹ + (((n - i : ℕ) : ℝ) ^ 2)⁻¹) := by
          have : 0 ≤ 4 / (n : ℝ) ^ 2 := by positivity
          nlinarith
  · have hj : (n : ℝ) / 2 ≤ (i : ℝ) := by linarith
    have : ((i : ℝ) ^ 2)⁻¹ ≤ 4 / (n : ℝ) ^ 2 := by
      rw [inv_le_comm₀ (by positivity) (by positivity)]
      calc (4 / (n : ℝ) ^ 2)⁻¹ = ((n : ℝ) / 2) ^ 2 := by field_simp; ring
        _ ≤ (i : ℝ) ^ 2 := by gcongr
    calc ((i : ℝ) ^ 2)⁻¹ * (((n - i : ℕ) : ℝ) ^ 2)⁻¹ ≤ (4 / (n : ℝ) ^ 2) * (((n - i : ℕ) : ℝ) ^ 2)⁻¹ := by
          gcongr
      _ ≤ 4 / (n : ℝ) ^ 2 * (((i : ℝ) ^ 2)⁻¹ + (((n - i : ℕ) : ℝ) ^ 2)⁻¹) := by
          have : 0 ≤ 4 / (n : ℝ) ^ 2 := by positivity
          nlinarith

private theorem sum_reflect (n : ℕ) :
    ∑ i ∈ Ioo 0 n, (((n - i : ℕ) : ℝ) ^ 2)⁻¹ = ∑ i ∈ Ioo 0 n, ((i : ℝ) ^ 2)⁻¹ := by
  refine Finset.sum_nbij' (fun i => n - i) (fun i => n - i) ?_ ?_ ?_ ?_ ?_
  · intro i hi
    simp only [mem_Ioo] at hi ⊢
    omega
  · intro i hi
    simp only [mem_Ioo] at hi ⊢
    omega
  · intro i hi
    simp only [mem_Ioo] at hi
    omega
  · intro i hi
    simp only [mem_Ioo] at hi
    omega
  · intro i _
    rfl

/-- `Σ_{0<i<n} 1/(i² (n−i)²) ≤ 16/n²`. -/
theorem sum_conv_le (n : ℕ) :
    ∑ i ∈ Ioo 0 n, ((i : ℝ) ^ 2)⁻¹ * (((n - i : ℕ) : ℝ) ^ 2)⁻¹ ≤ 16 / (n : ℝ) ^ 2 := by
  calc ∑ i ∈ Ioo 0 n, ((i : ℝ) ^ 2)⁻¹ * (((n - i : ℕ) : ℝ) ^ 2)⁻¹
      ≤ ∑ i ∈ Ioo 0 n, 4 / (n : ℝ) ^ 2 * (((i : ℝ) ^ 2)⁻¹ + (((n - i : ℕ) : ℝ) ^ 2)⁻¹) :=
        Finset.sum_le_sum fun i hi => term_le n i hi
    _ = 4 / (n : ℝ) ^ 2 * (∑ i ∈ Ioo 0 n, ((i : ℝ) ^ 2)⁻¹ +
          ∑ i ∈ Ioo 0 n, (((n - i : ℕ) : ℝ) ^ 2)⁻¹) := by
        rw [← Finset.mul_sum, Finset.sum_add_distrib]
    _ ≤ 4 / (n : ℝ) ^ 2 * (2 + 2) := by
        rw [sum_reflect]
        have h := sum_Ioo_inv_sq_le (α := ℝ) 0 n
        norm_num at h
        gcongr
    _ = 16 / (n : ℝ) ^ 2 := by ring

/-- `Σ_{0<i<n} Σ_{0<j<n−i} 1/(i² j² (n−i−j)²) ≤ 256/n²`. -/
theorem sum_conv3_le (n : ℕ) :
    ∑ i ∈ Ioo 0 n, ∑ j ∈ Ioo 0 (n - i),
      ((i : ℝ) ^ 2)⁻¹ * ((j : ℝ) ^ 2)⁻¹ * (((n - i - j : ℕ) : ℝ) ^ 2)⁻¹ ≤ 256 / (n : ℝ) ^ 2 := by
  calc ∑ i ∈ Ioo 0 n, ∑ j ∈ Ioo 0 (n - i),
      ((i : ℝ) ^ 2)⁻¹ * ((j : ℝ) ^ 2)⁻¹ * (((n - i - j : ℕ) : ℝ) ^ 2)⁻¹
      = ∑ i ∈ Ioo 0 n, ((i : ℝ) ^ 2)⁻¹ * ∑ j ∈ Ioo 0 (n - i),
          ((j : ℝ) ^ 2)⁻¹ * (((n - i - j : ℕ) : ℝ) ^ 2)⁻¹ := by
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun j _ => ?_
        ring
    _ ≤ ∑ i ∈ Ioo 0 n, ((i : ℝ) ^ 2)⁻¹ * (16 / (((n - i : ℕ) : ℝ)) ^ 2) := by
        refine Finset.sum_le_sum fun i _ => ?_
        gcongr
        exact sum_conv_le (n - i)
    _ = 16 * ∑ i ∈ Ioo 0 n, ((i : ℝ) ^ 2)⁻¹ * (((n - i : ℕ) : ℝ) ^ 2)⁻¹ := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        ring
    _ ≤ 16 * (16 / (n : ℝ) ^ 2) := by gcongr; exact sum_conv_le n
    _ = 256 / (n : ℝ) ^ 2 := by ring

/-- `(n/(n−1))ⁿ ≤ 6` for `n ≥ 2`. -/
private theorem ratio_pow_le (n : ℕ) (hn : 2 ≤ n) :
    ((n : ℝ) / ((n : ℝ) - 1)) ^ n ≤ 6 := by
  have hn1 : (1 : ℝ) < n := by exact_mod_cast (show 1 < n by omega)
  set x : ℝ := 1 / ((n : ℝ) - 1) with hx
  have hx0 : 0 < x := by rw [hx]; exact div_pos one_pos (by linarith)
  have hx1 : x ≤ 1 := by
    rw [hx, div_le_one (by linarith)]
    have : (2 : ℝ) ≤ n := by exact_mod_cast hn
    linarith
  have hratio : (n : ℝ) / ((n : ℝ) - 1) = 1 + x := by
    rw [hx]; field_simp; ring
  have hm : ((n - 1 : ℕ) : ℝ) * x = 1 := by
    rw [Nat.cast_sub (by omega), hx]; push_cast; field_simp
  rw [hratio, show n = (n - 1) + 1 by omega, pow_succ]
  have h1 : (1 + x) ^ (n - 1) ≤ Real.exp 1 := by
    calc (1 + x) ^ (n - 1) ≤ (Real.exp x) ^ (n - 1) := by
          gcongr
          linarith [Real.add_one_le_exp x]
      _ = Real.exp 1 := by rw [← Real.exp_nat_mul, hm]
  have h2 : Real.exp 1 < 3 := by
    have := Real.exp_one_lt_d9
    linarith
  have h3 : (0 : ℝ) ≤ (1 + x) ^ (n - 1) := by positivity
  calc (1 + x) ^ (n - 1) * (1 + x) ≤ Real.exp 1 * 2 := by
        gcongr
        linarith
    _ ≤ 6 := by linarith

/-- The radius loss: `Dᵐ ≤ 6 (D − D/n)ᵐ` for `m ≤ n` and `n ≥ 2`. -/
theorem pow_le_six_mul (n : ℕ) (hn : 2 ≤ n) (m : ℕ) (hm : m ≤ n) {D : ℝ} (hD : 0 ≤ D) :
    D ^ m ≤ 6 * (D - D / n) ^ m := by
  have hn1 : (1 : ℝ) < n := by exact_mod_cast (show 1 < n by omega)
  have hn0 : (0 : ℝ) < n := by linarith
  have hd : D - D / n = D * (((n : ℝ) - 1) / n) := by field_simp
  have hθ : 1 ≤ (n : ℝ) / ((n : ℝ) - 1) := by
    rw [le_div_iff₀ (by linarith)]; linarith
  have hD' : D = (D * (((n : ℝ) - 1) / n)) * ((n : ℝ) / ((n : ℝ) - 1)) := by
    field_simp
  rw [hd]
  calc D ^ m = (D * (((n : ℝ) - 1) / n)) ^ m * ((n : ℝ) / ((n : ℝ) - 1)) ^ m := by
        conv_lhs => rw [hD']
        rw [mul_pow]
    _ ≤ (D * (((n : ℝ) - 1) / n)) ^ m * ((n : ℝ) / ((n : ℝ) - 1)) ^ n := by
        gcongr
    _ ≤ (D * (((n : ℝ) - 1) / n)) ^ m * 6 := by
        have : 0 ≤ (D * (((n : ℝ) - 1) / n)) ^ m := by
          apply pow_nonneg; apply mul_nonneg hD; apply div_nonneg <;> linarith
        gcongr
        exact ratio_pow_le n hn
    _ = 6 * (D * (((n : ℝ) - 1) / n)) ^ m := by ring

end QS.MagneticTime
