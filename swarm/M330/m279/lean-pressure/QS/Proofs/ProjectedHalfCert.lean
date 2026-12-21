module

public import QS.Data.ProjectedHalfCert
public import Mathlib.Basic.Real.Basic
import QS.Lib.CertSum
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

/-! M279 prototype. The half-speed and 4/3 eliminations of X313 (certificates.md, families half
and third): for `A > 1` the three lowered inputs in `A = x 0, r = x 1` have no common zero. The
integer identities `∑ hⱼ fⱼ = d·P` are checked in `QS.Data.ProjectedHalfCert` by `decide +kernel`;
`P = A²(A²-1)²(36A²+25)` and `A⁷(A²-1)²` are positive for `A > 1`. -/

public section

namespace QS.Projected.HalfCert

open QS.Cert

private theorem mono_A (x : ℕ → ℝ) (k : ℕ) (hk : 0 < k) (hk' : k < 256) : mono x k = x 0 ^ k := by
  unfold mono
  rw [Finset.prod_eq_single 0]
  · simp [digit, Nat.mod_eq_of_lt hk']
  · intro i _ hi
    have : digit k i = 0 := by
      unfold digit
      have : k < 256 ^ i := lt_of_lt_of_le hk' (by
        calc 256 = 256 ^ 1 := (pow_one _).symm
          _ ≤ 256 ^ i := Nat.pow_le_pow_right (by norm_num) (Nat.one_le_iff_ne_zero.mpr hi))
      simp [Nat.div_eq_of_lt this]
    simp [this]
  · intro h
    exact absurd (Finset.mem_range.mpr hk) h

private theorem sq_pos' {y : ℝ} (hy : 1 < y) : 0 < (y ^ 2 - 1) ^ 2 := by
  have h1 : 0 < y ^ 2 - 1 := by nlinarith
  positivity

/-- The half-speed target: proportional coefficients of `A²(A²-1)²(36A²+25)`. -/
private theorem half_poly {y c2 c4 c6 c8 : ℝ} (hy : 1 < y) (h8 : c8 ≠ 0) (h2 : 36 * c2 = 25 * c8)
    (h4 : 36 * c4 = -14 * c8) (h6 : 36 * c6 = -47 * c8)
    (h : (c2 * y ^ 2 + (c4 * y ^ 4 + (c6 * y ^ 6 + c8 * y ^ 8))) * 1 = 0) : False := by
  have key : c8 * (y ^ 2 * (y ^ 2 - 1) ^ 2 * (36 * y ^ 2 + 25)) = 0 := by
    linear_combination 36 * h - y ^ 2 * h2 - y ^ 4 * h4 - y ^ 6 * h6
  have hp : 0 < y ^ 2 * (y ^ 2 - 1) ^ 2 * (36 * y ^ 2 + 25) := by
    have := sq_pos' hy
    have h0 : 0 < y := by linarith
    positivity
  rcases mul_eq_zero.mp key with h | h
  · exact h8 h
  · exact hp.ne' h

/-- The 4/3 target: proportional coefficients of `A⁷(A²-1)²`. -/
private theorem third_poly {y c7 c9 c11 : ℝ} (hy : 1 < y) (h11 : c11 ≠ 0) (h7 : c7 = c11)
    (h9 : c9 = -2 * c11) (h : (c7 * y ^ 7 + (c9 * y ^ 9 + c11 * y ^ 11)) * 1 = 0) : False := by
  have key : c11 * (y ^ 7 * (y ^ 2 - 1) ^ 2) = 0 := by
    linear_combination h - y ^ 9 * h9 - y ^ 7 * h7
  have hp : 0 < y ^ 7 * (y ^ 2 - 1) ^ 2 := by
    have := sq_pos' hy
    have h0 : 0 < y := by linarith
    positivity
  rcases mul_eq_zero.mp key with h | h
  · exact h11 h
  · exact hp.ne' h

/-- Half speed, both wave choices: no common zero for `A > 1`. -/
theorem no_zeroH (x : ℕ → ℝ) (hA : 1 < x 0) (hQ : eval x inHQ = 0) (hM : eval x inHM = 0)
    (hP : eval x inHP = 0) : False := by
  have h := checkSum_sound x sumH checkH
  simp only [sumH, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, hQ, hM, hP,
    mul_zero, zero_add, add_zero, eval_cons, eval_nil] at h
  rw [mono_A x 2 (by norm_num) (by norm_num), mono_A x 4 (by norm_num) (by norm_num),
    mono_A x 6 (by norm_num) (by norm_num), mono_A x 8 (by norm_num) (by norm_num)] at h
  simp only [mono_zero, mul_one, add_zero] at h
  push_cast at h
  exact half_poly hA (by norm_num) (by norm_num) (by norm_num) (by norm_num) h

/-- The 4/3 high cubic (26C): no common zero for `A > 1`. -/
theorem no_zeroT (x : ℕ → ℝ) (hA : 1 < x 0) (hQ : eval x inTQ = 0) (hR : eval x inTR = 0)
    (hS : eval x inTS = 0) : False := by
  have h := checkSum_sound x sumT checkT
  simp only [sumT, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, hQ, hR, hS,
    mul_zero, zero_add, add_zero, eval_cons, eval_nil] at h
  rw [mono_A x 7 (by norm_num) (by norm_num), mono_A x 9 (by norm_num) (by norm_num),
    mono_A x 11 (by norm_num) (by norm_num)] at h
  simp only [mono_zero, mul_one, add_zero] at h
  push_cast at h
  exact third_poly hA (by norm_num) (by norm_num) (by norm_num) h

end QS.Projected.HalfCert
