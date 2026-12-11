module

public import QS.Proofs.GermPoleResults
public import QS.Data.GermPoleCoverRegular
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Generated from cert_regular.json. Face identities, guarded substitutions and
cofactors are checked over the entire rational cell. -/
public section
namespace QS.GermPole.CoverRegular
open Data
variable {K : Type*} [Field K] [CharZero K]

set_option maxRecDepth 16384
-- Normalization of the larger polarized faces and their cofactors.
set_option maxHeartbeats 8000000

/-- bounded. -/
private theorem leaf0 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : p.m = 0)
    (c1 : p.b = 0)
    (c2 : 0 ≤ p.q)
    (c3 : 0 < ((1 : ℚ) + ((-1 : ℚ) * p.q)))
    (c4 : p.q = 0) : RegularResult p := by
  have hc : InCell p.m p.b p.q regular0Basis := by
    intro v hv
    simp only [regular0Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : regular0M.value p.env = (p.m : K) := by
    change ((0 : ℚ) : K) = (p.m : K)
    exact_mod_cast (show (0 : ℚ) = p.m by linarith)
  have hbSub : regular0B.value p.env = (p.b : K) := by
    change ((0 : ℚ) : K) = (p.b : K)
    exact_mod_cast (show (0 : ℚ) = p.b by linarith)
  have hqSub : regular0Q.value p.env = (p.q : K) := by
    change ((0 : ℚ) : K) = (p.q : K)
    exact_mod_cast (show (0 : ℚ) = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub regular0S (by decide +kernel)
  change ((p.X ^ 2) + (((-1 : ℚ) : K) * (p.param 1))) = 0 at fS
  push_cast at fS
  have fB := FaceRecord.sound sys hc hmSub hbSub hqSub regular0B (by decide +kernel)
  change ((((((p.L ^ 3) + (((-2 : ℚ) : K) * (p.X ^ 3))) + ((((1/2 : ℚ) : K) * p.L) * (p.param 1))) + ((((-5 : ℚ) : K) * p.X) * (p.L ^ 2))) + ((((-2 : ℚ) : K) * p.X) * (p.param 1))) + ((((15/2 : ℚ) : K) * p.L) * (p.X ^ 2))) = 0 at fB
  push_cast at fB
  have hn1 : (-1 : K) ≠ 0 := by
    have h : (-1 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol2 : (p.param 1) = ((-1 : K) * (p.X ^ 2)) / (-1 : K) := by
    apply (eq_div_iff hn1).2
    linear_combination fS
  have hs3 : (0 : K) = (-1 : K)^1 * ((p.X ^ 2) + ((-1 : K) * (p.param 1))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi4 : (0 : K) = 0 ↔ ((p.X ^ 2) + ((-1 : K) * (p.param 1))) = 0 :=
    hs3 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hs5 : (((((-1 : K) * (p.L ^ 3)) + ((4 : K) * (p.X ^ 3))) + (((-8 : K) * p.L) * (p.X ^ 2))) + (((5 : K) * p.X) * (p.L ^ 2))) = (-1 : K)^1 * ((((((p.L ^ 3) + ((-2 : K) * (p.X ^ 3))) + (((1/2 : K) * p.L) * (p.param 1))) + (((-5 : K) * p.X) * (p.L ^ 2))) + (((-2 : K) * p.X) * (p.param 1))) + (((15/2 : K) * p.L) * (p.X ^ 2))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi6 : (((((-1 : K) * (p.L ^ 3)) + ((4 : K) * (p.X ^ 3))) + (((-8 : K) * p.L) * (p.X ^ 2))) + (((5 : K) * p.X) * (p.L ^ 2))) = 0 ↔ ((((((p.L ^ 3) + ((-2 : K) * (p.X ^ 3))) + (((1/2 : K) * p.L) * (p.param 1))) + (((-5 : K) * p.X) * (p.L ^ 2))) + (((-2 : K) * p.X) * (p.param 1))) + (((15/2 : K) * p.L) * (p.X ^ 2))) = 0 :=
    hs5 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hs7 : ((-1 : K) * (p.X ^ 2)) = (-1 : K)^1 * (p.param 1) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi8 : ((-1 : K) * (p.X ^ 2)) = 0 ↔ (p.param 1) = 0 :=
    hs7 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hg9 : p.X ≠ 0 := by
    intro hz
    apply (hi8.not.mpr hh)
    calc ((-1 : K) * (p.X ^ 2)) = p.X * ((-1 : K) * p.X) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn10 : p.X ≠ 0 := by
    have h : ((1 : K) * p.X^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg9))
    convert h using 1 <;> ring
  let ratio := p.L / p.X
  have ratio_eq : p.L = ratio*p.X := (div_mul_cancel₀ p.L hn10).symm
  have hs11 : (((((4 : K) * (p.X ^ 3)) + (((-1 : K) * (ratio ^ 3)) * (p.X ^ 3))) + (((-8 : K) * ratio) * (p.X ^ 3))) + (((5 : K) * (ratio ^ 2)) * (p.X ^ 3))) = (1 : K)^3 * (((((-1 : K) * (p.L ^ 3)) + ((4 : K) * (p.X ^ 3))) + (((-8 : K) * p.L) * (p.X ^ 2))) + (((5 : K) * p.X) * (p.L ^ 2))) := by
    rw [ratio_eq] <;> field_simp [one_ne_zero] <;> ring
  have hi12 : (((((4 : K) * (p.X ^ 3)) + (((-1 : K) * (ratio ^ 3)) * (p.X ^ 3))) + (((-8 : K) * ratio) * (p.X ^ 3))) + (((5 : K) * (ratio ^ 2)) * (p.X ^ 3))) = 0 ↔ (((((-1 : K) * (p.L ^ 3)) + ((4 : K) * (p.X ^ 3))) + (((-8 : K) * p.L) * (p.X ^ 2))) + (((5 : K) * p.X) * (p.L ^ 2))) = 0 :=
    hs11 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 3 one_ne_zero))
  have hs13 : (((((-4 : K) * (p.X ^ 3)) + ((ratio ^ 3) * (p.X ^ 3))) + (((-5 : K) * (ratio ^ 2)) * (p.X ^ 3))) + (((8 : K) * ratio) * (p.X ^ 3))) = (1 : K)^3 * ((((p.L ^ 3) + ((-4 : K) * (p.X ^ 3))) + (((-5 : K) * p.X) * (p.L ^ 2))) + (((8 : K) * p.L) * (p.X ^ 2))) := by
    rw [ratio_eq] <;> field_simp [one_ne_zero] <;> ring
  have hi14 : (((((-4 : K) * (p.X ^ 3)) + ((ratio ^ 3) * (p.X ^ 3))) + (((-5 : K) * (ratio ^ 2)) * (p.X ^ 3))) + (((8 : K) * ratio) * (p.X ^ 3))) = 0 ↔ ((((p.L ^ 3) + ((-4 : K) * (p.X ^ 3))) + (((-5 : K) * p.X) * (p.L ^ 2))) + (((8 : K) * p.L) * (p.X ^ 2))) = 0 :=
    hs13 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 3 one_ne_zero))
  have hg15 : p.X ≠ 0 := by
    intro hz
    apply (hi8.not.mpr hh)
    calc ((-1 : K) * (p.X ^ 2)) = p.X * ((-1 : K) * p.X) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn16 : ((-1 : K) * (p.X ^ 3)) ≠ 0 := by
    have h : ((-1 : K) * p.X^3) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 3 hg15))
    convert h using 1 <;> ring
  have eq17 : ((((-4 : K) + (ratio ^ 3)) + ((-5 : K) * (ratio ^ 2))) + ((8 : K) * ratio)) = 0 := by
    apply (mul_eq_zero.mp (_ : ((-1 : K) * (p.X ^ 3)) * ((((-4 : K) + (ratio ^ 3)) + ((-5 : K) * (ratio ^ 2))) + ((8 : K) * ratio)) = 0)).resolve_left hn16
    linear_combination (hi12.2 (hi6.2 fB))
  have ht18 : (0 : K) ^ 1 = 0 := by
    ring
  have ht19 : (((((-4 : K) * (p.X ^ 3)) + ((ratio ^ 3) * (p.X ^ 3))) + (((-5 : K) * (ratio ^ 2)) * (p.X ^ 3))) + (((8 : K) * ratio) * (p.X ^ 3))) ^ 1 = 0 := by
    linear_combination ((p.X ^ 3)) * eq17
  have target20 : ((p.X ^ 2) + ((-1 : K) * (p.param 1))) = 0 := by
    linear_combination (hi4.1 (pow_eq_zero ht18))
  have target21 : (((p.L + ((-2 : K) * p.X)) ^ 2) * (p.L + ((-1 : K) * p.X))) = 0 := by
    linear_combination (hi14.1 (pow_eq_zero ht19))
  refine Or.inl ⟨by linarith, (by linear_combination target20), (by linear_combination target21)⟩

/-- subwall. -/
private theorem leaf1 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : p.m = 0)
    (c1 : p.b = 0)
    (c2 : 0 ≤ p.q)
    (c3 : 0 < ((1 : ℚ) + ((-1 : ℚ) * p.q)))
    (c4 : 0 < p.q) : RegularResult p := by
  have hc : InCell p.m p.b p.q regular1Basis := by
    intro v hv
    simp only [regular1Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : regular1M.value p.env = (p.m : K) := by
    change ((0 : ℚ) : K) = (p.m : K)
    exact_mod_cast (show (0 : ℚ) = p.m by linarith)
  have hbSub : regular1B.value p.env = (p.b : K) := by
    change ((0 : ℚ) : K) = (p.b : K)
    exact_mod_cast (show (0 : ℚ) = p.b by linarith)
  have hqSub : regular1Q.value p.env = (p.q : K) := by
    change (p.q : K) = (p.q : K)
    exact_mod_cast (show p.q = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub regular1S (by decide +kernel)
  change ((p.X ^ 2) + (((-1 : ℚ) : K) * (p.param 1))) = 0 at fS
  push_cast at fS
  have fW := FaceRecord.sound sys hc hmSub hbSub hqSub regular1W (by decide +kernel)
  change ((((((((((-2 : ℚ) : K) * p.P) * (p.param 1)) + ((((2 : ℚ) : K) * p.P) * (p.L ^ 2))) + ((((6 : ℚ) : K) * p.P) * (p.X ^ 2))) + (((((1/2 : ℚ) : K) * p.P) * (p.q : K)) * (p.L ^ 2))) + (((((-6 : ℚ) : K) * p.L) * p.P) * p.X)) + (((((-1/4 : ℚ) : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + ((((((-1/2 : ℚ) : K) * p.L) * p.P) * p.X) * (p.q : K))) = 0 at fW
  push_cast at fW
  have fA := FaceRecord.sound sys hc hmSub hbSub hqSub regular1A (by decide +kernel)
  change ((((((((((-35/2 : ℚ) : K) * p.P) * (p.param 1)) + ((((29/2 : ℚ) : K) * p.P) * (p.L ^ 2))) + ((((89/2 : ℚ) : K) * p.P) * (p.X ^ 2))) + (((((-85/2 : ℚ) : K) * p.L) * p.P) * p.X)) + (((((-35/16 : ℚ) : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + (((((35/8 : ℚ) : K) * p.P) * (p.q : K)) * (p.L ^ 2))) + ((((((-35/8 : ℚ) : K) * p.L) * p.P) * p.X) * (p.q : K))) = 0 at fA
  push_cast at fA
  have fB := FaceRecord.sound sys hc hmSub hbSub hqSub regular1B (by decide +kernel)
  change ((((((p.L ^ 3) + (((-2 : ℚ) : K) * (p.X ^ 3))) + ((((1/2 : ℚ) : K) * p.L) * (p.param 1))) + ((((-5 : ℚ) : K) * p.X) * (p.L ^ 2))) + ((((-2 : ℚ) : K) * p.X) * (p.param 1))) + ((((15/2 : ℚ) : K) * p.L) * (p.X ^ 2))) = 0 at fB
  push_cast at fB
  have hP0 : p.P ≠ 0 := hP (by linarith)
  have hn1 : (-1 : K) ≠ 0 := by
    have h : (-1 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol2 : (p.param 1) = ((-1 : K) * (p.X ^ 2)) / (-1 : K) := by
    apply (eq_div_iff hn1).2
    linear_combination fS
  have hs3 : (0 : K) = (-1 : K)^1 * ((p.X ^ 2) + ((-1 : K) * (p.param 1))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi4 : (0 : K) = 0 ↔ ((p.X ^ 2) + ((-1 : K) * (p.param 1))) = 0 :=
    hs3 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hs5 : ((((((((-4 : K) * p.P) * (p.X ^ 2)) + (((-2 : K) * p.P) * (p.L ^ 2))) + ((((6 : K) * p.L) * p.P) * p.X)) + ((((-1/2 : K) * p.P) * (p.q : K)) * (p.L ^ 2))) + ((((1/4 : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + (((((1/2 : K) * p.L) * p.P) * p.X) * (p.q : K))) = (-1 : K)^1 * (((((((((-2 : K) * p.P) * (p.param 1)) + (((2 : K) * p.P) * (p.L ^ 2))) + (((6 : K) * p.P) * (p.X ^ 2))) + ((((1/2 : K) * p.P) * (p.q : K)) * (p.L ^ 2))) + ((((-6 : K) * p.L) * p.P) * p.X)) + ((((-1/4 : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + (((((-1/2 : K) * p.L) * p.P) * p.X) * (p.q : K))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi6 : ((((((((-4 : K) * p.P) * (p.X ^ 2)) + (((-2 : K) * p.P) * (p.L ^ 2))) + ((((6 : K) * p.L) * p.P) * p.X)) + ((((-1/2 : K) * p.P) * (p.q : K)) * (p.L ^ 2))) + ((((1/4 : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + (((((1/2 : K) * p.L) * p.P) * p.X) * (p.q : K))) = 0 ↔ (((((((((-2 : K) * p.P) * (p.param 1)) + (((2 : K) * p.P) * (p.L ^ 2))) + (((6 : K) * p.P) * (p.X ^ 2))) + ((((1/2 : K) * p.P) * (p.q : K)) * (p.L ^ 2))) + ((((-6 : K) * p.L) * p.P) * p.X)) + ((((-1/4 : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + (((((-1/2 : K) * p.L) * p.P) * p.X) * (p.q : K))) = 0 :=
    hs5 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hs7 : ((((((((-27 : K) * p.P) * (p.X ^ 2)) + (((-29/2 : K) * p.P) * (p.L ^ 2))) + ((((-35/8 : K) * p.P) * (p.q : K)) * (p.L ^ 2))) + ((((35/16 : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + ((((85/2 : K) * p.L) * p.P) * p.X)) + (((((35/8 : K) * p.L) * p.P) * p.X) * (p.q : K))) = (-1 : K)^1 * (((((((((-35/2 : K) * p.P) * (p.param 1)) + (((29/2 : K) * p.P) * (p.L ^ 2))) + (((89/2 : K) * p.P) * (p.X ^ 2))) + ((((-85/2 : K) * p.L) * p.P) * p.X)) + ((((-35/16 : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + ((((35/8 : K) * p.P) * (p.q : K)) * (p.L ^ 2))) + (((((-35/8 : K) * p.L) * p.P) * p.X) * (p.q : K))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi8 : ((((((((-27 : K) * p.P) * (p.X ^ 2)) + (((-29/2 : K) * p.P) * (p.L ^ 2))) + ((((-35/8 : K) * p.P) * (p.q : K)) * (p.L ^ 2))) + ((((35/16 : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + ((((85/2 : K) * p.L) * p.P) * p.X)) + (((((35/8 : K) * p.L) * p.P) * p.X) * (p.q : K))) = 0 ↔ (((((((((-35/2 : K) * p.P) * (p.param 1)) + (((29/2 : K) * p.P) * (p.L ^ 2))) + (((89/2 : K) * p.P) * (p.X ^ 2))) + ((((-85/2 : K) * p.L) * p.P) * p.X)) + ((((-35/16 : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + ((((35/8 : K) * p.P) * (p.q : K)) * (p.L ^ 2))) + (((((-35/8 : K) * p.L) * p.P) * p.X) * (p.q : K))) = 0 :=
    hs7 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hs9 : (((((-1 : K) * (p.L ^ 3)) + ((4 : K) * (p.X ^ 3))) + (((-8 : K) * p.L) * (p.X ^ 2))) + (((5 : K) * p.X) * (p.L ^ 2))) = (-1 : K)^1 * ((((((p.L ^ 3) + ((-2 : K) * (p.X ^ 3))) + (((1/2 : K) * p.L) * (p.param 1))) + (((-5 : K) * p.X) * (p.L ^ 2))) + (((-2 : K) * p.X) * (p.param 1))) + (((15/2 : K) * p.L) * (p.X ^ 2))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi10 : (((((-1 : K) * (p.L ^ 3)) + ((4 : K) * (p.X ^ 3))) + (((-8 : K) * p.L) * (p.X ^ 2))) + (((5 : K) * p.X) * (p.L ^ 2))) = 0 ↔ ((((((p.L ^ 3) + ((-2 : K) * (p.X ^ 3))) + (((1/2 : K) * p.L) * (p.param 1))) + (((-5 : K) * p.X) * (p.L ^ 2))) + (((-2 : K) * p.X) * (p.param 1))) + (((15/2 : K) * p.L) * (p.X ^ 2))) = 0 :=
    hs9 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hs11 : ((-1 : K) * (p.X ^ 2)) = (-1 : K)^1 * (p.param 1) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi12 : ((-1 : K) * (p.X ^ 2)) = 0 ↔ (p.param 1) = 0 :=
    hs11 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hg13 : p.X ≠ 0 := by
    intro hz
    apply (hi12.not.mpr hh)
    calc ((-1 : K) * (p.X ^ 2)) = p.X * ((-1 : K) * p.X) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn14 : p.X ≠ 0 := by
    have h : ((1 : K) * p.X^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg13))
    convert h using 1 <;> ring
  let ratio := p.L / p.X
  have ratio_eq : p.L = ratio*p.X := (div_mul_cancel₀ p.L hn14).symm
  have hs15 : ((((((((-4 : K) * p.P) * (p.X ^ 2)) + ((((-2 : K) * p.P) * (ratio ^ 2)) * (p.X ^ 2))) + ((((6 : K) * p.P) * ratio) * (p.X ^ 2))) + (((((1/2 : K) * p.P) * ratio) * (p.q : K)) * (p.X ^ 2))) + (((((-1/2 : K) * p.P) * (p.q : K)) * (ratio ^ 2)) * (p.X ^ 2))) + (((((1/4 : K) * p.P) * (ratio ^ 2)) * (p.X ^ 2)) * ((p.q : K) ^ 2))) = (1 : K)^2 * ((((((((-4 : K) * p.P) * (p.X ^ 2)) + (((-2 : K) * p.P) * (p.L ^ 2))) + ((((6 : K) * p.L) * p.P) * p.X)) + ((((-1/2 : K) * p.P) * (p.q : K)) * (p.L ^ 2))) + ((((1/4 : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + (((((1/2 : K) * p.L) * p.P) * p.X) * (p.q : K))) := by
    rw [ratio_eq] <;> field_simp [one_ne_zero] <;> ring
  have hi16 : ((((((((-4 : K) * p.P) * (p.X ^ 2)) + ((((-2 : K) * p.P) * (ratio ^ 2)) * (p.X ^ 2))) + ((((6 : K) * p.P) * ratio) * (p.X ^ 2))) + (((((1/2 : K) * p.P) * ratio) * (p.q : K)) * (p.X ^ 2))) + (((((-1/2 : K) * p.P) * (p.q : K)) * (ratio ^ 2)) * (p.X ^ 2))) + (((((1/4 : K) * p.P) * (ratio ^ 2)) * (p.X ^ 2)) * ((p.q : K) ^ 2))) = 0 ↔ ((((((((-4 : K) * p.P) * (p.X ^ 2)) + (((-2 : K) * p.P) * (p.L ^ 2))) + ((((6 : K) * p.L) * p.P) * p.X)) + ((((-1/2 : K) * p.P) * (p.q : K)) * (p.L ^ 2))) + ((((1/4 : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + (((((1/2 : K) * p.L) * p.P) * p.X) * (p.q : K))) = 0 :=
    hs15 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 2 one_ne_zero))
  have hs17 : ((((((((-27 : K) * p.P) * (p.X ^ 2)) + ((((-29/2 : K) * p.P) * (ratio ^ 2)) * (p.X ^ 2))) + ((((85/2 : K) * p.P) * ratio) * (p.X ^ 2))) + (((((-35/8 : K) * p.P) * (p.q : K)) * (ratio ^ 2)) * (p.X ^ 2))) + (((((35/8 : K) * p.P) * ratio) * (p.q : K)) * (p.X ^ 2))) + (((((35/16 : K) * p.P) * (ratio ^ 2)) * (p.X ^ 2)) * ((p.q : K) ^ 2))) = (1 : K)^2 * ((((((((-27 : K) * p.P) * (p.X ^ 2)) + (((-29/2 : K) * p.P) * (p.L ^ 2))) + ((((-35/8 : K) * p.P) * (p.q : K)) * (p.L ^ 2))) + ((((35/16 : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + ((((85/2 : K) * p.L) * p.P) * p.X)) + (((((35/8 : K) * p.L) * p.P) * p.X) * (p.q : K))) := by
    rw [ratio_eq] <;> field_simp [one_ne_zero] <;> ring
  have hi18 : ((((((((-27 : K) * p.P) * (p.X ^ 2)) + ((((-29/2 : K) * p.P) * (ratio ^ 2)) * (p.X ^ 2))) + ((((85/2 : K) * p.P) * ratio) * (p.X ^ 2))) + (((((-35/8 : K) * p.P) * (p.q : K)) * (ratio ^ 2)) * (p.X ^ 2))) + (((((35/8 : K) * p.P) * ratio) * (p.q : K)) * (p.X ^ 2))) + (((((35/16 : K) * p.P) * (ratio ^ 2)) * (p.X ^ 2)) * ((p.q : K) ^ 2))) = 0 ↔ ((((((((-27 : K) * p.P) * (p.X ^ 2)) + (((-29/2 : K) * p.P) * (p.L ^ 2))) + ((((-35/8 : K) * p.P) * (p.q : K)) * (p.L ^ 2))) + ((((35/16 : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + ((((85/2 : K) * p.L) * p.P) * p.X)) + (((((35/8 : K) * p.L) * p.P) * p.X) * (p.q : K))) = 0 :=
    hs17 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 2 one_ne_zero))
  have hs19 : (((((4 : K) * (p.X ^ 3)) + (((-1 : K) * (ratio ^ 3)) * (p.X ^ 3))) + (((-8 : K) * ratio) * (p.X ^ 3))) + (((5 : K) * (ratio ^ 2)) * (p.X ^ 3))) = (1 : K)^3 * (((((-1 : K) * (p.L ^ 3)) + ((4 : K) * (p.X ^ 3))) + (((-8 : K) * p.L) * (p.X ^ 2))) + (((5 : K) * p.X) * (p.L ^ 2))) := by
    rw [ratio_eq] <;> field_simp [one_ne_zero] <;> ring
  have hi20 : (((((4 : K) * (p.X ^ 3)) + (((-1 : K) * (ratio ^ 3)) * (p.X ^ 3))) + (((-8 : K) * ratio) * (p.X ^ 3))) + (((5 : K) * (ratio ^ 2)) * (p.X ^ 3))) = 0 ↔ (((((-1 : K) * (p.L ^ 3)) + ((4 : K) * (p.X ^ 3))) + (((-8 : K) * p.L) * (p.X ^ 2))) + (((5 : K) * p.X) * (p.L ^ 2))) = 0 :=
    hs19 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 3 one_ne_zero))
  have hg21 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg22 : p.X ≠ 0 := by
    intro hz
    apply (hi12.not.mpr hh)
    calc ((-1 : K) * (p.X ^ 2)) = p.X * ((-1 : K) * p.X) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn23 : (((1/4 : K) * p.P) * (p.X ^ 2)) ≠ 0 := by
    have h : (((1/4 : K) * p.P^1) * p.X^2) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg21)) (pow_ne_zero 2 hg22))
    convert h using 1 <;> ring
  have eq24 : ((((((-16 : K) + ((-8 : K) * (ratio ^ 2))) + ((24 : K) * ratio)) + ((ratio ^ 2) * ((p.q : K) ^ 2))) + (((-2 : K) * (p.q : K)) * (ratio ^ 2))) + (((2 : K) * ratio) * (p.q : K))) = 0 := by
    apply (mul_eq_zero.mp (_ : (((1/4 : K) * p.P) * (p.X ^ 2)) * ((((((-16 : K) + ((-8 : K) * (ratio ^ 2))) + ((24 : K) * ratio)) + ((ratio ^ 2) * ((p.q : K) ^ 2))) + (((-2 : K) * (p.q : K)) * (ratio ^ 2))) + (((2 : K) * ratio) * (p.q : K))) = 0)).resolve_left hn23
    linear_combination (hi16.2 (hi6.2 fW))
  have hg25 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg26 : p.X ≠ 0 := by
    intro hz
    apply (hi12.not.mpr hh)
    calc ((-1 : K) * (p.X ^ 2)) = p.X * ((-1 : K) * p.X) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn27 : (((1/16 : K) * p.P) * (p.X ^ 2)) ≠ 0 := by
    have h : (((1/16 : K) * p.P^1) * p.X^2) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg25)) (pow_ne_zero 2 hg26))
    convert h using 1 <;> ring
  have eq28 : ((((((-432 : K) + ((-232 : K) * (ratio ^ 2))) + ((680 : K) * ratio)) + (((-70 : K) * (p.q : K)) * (ratio ^ 2))) + (((35 : K) * (ratio ^ 2)) * ((p.q : K) ^ 2))) + (((70 : K) * ratio) * (p.q : K))) = 0 := by
    apply (mul_eq_zero.mp (_ : (((1/16 : K) * p.P) * (p.X ^ 2)) * ((((((-432 : K) + ((-232 : K) * (ratio ^ 2))) + ((680 : K) * ratio)) + (((-70 : K) * (p.q : K)) * (ratio ^ 2))) + (((35 : K) * (ratio ^ 2)) * ((p.q : K) ^ 2))) + (((70 : K) * ratio) * (p.q : K))) = 0)).resolve_left hn27
    linear_combination (hi18.2 (hi8.2 fA))
  have hg29 : p.X ≠ 0 := by
    intro hz
    apply (hi12.not.mpr hh)
    calc ((-1 : K) * (p.X ^ 2)) = p.X * ((-1 : K) * p.X) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn30 : ((-1 : K) * (p.X ^ 3)) ≠ 0 := by
    have h : ((-1 : K) * p.X^3) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 3 hg29))
    convert h using 1 <;> ring
  have eq31 : ((((-4 : K) + (ratio ^ 3)) + ((-5 : K) * (ratio ^ 2))) + ((8 : K) * ratio)) = 0 := by
    apply (mul_eq_zero.mp (_ : ((-1 : K) * (p.X ^ 3)) * ((((-4 : K) + (ratio ^ 3)) + ((-5 : K) * (ratio ^ 2))) + ((8 : K) * ratio)) = 0)).resolve_left hn30
    linear_combination (hi20.2 (hi10.2 fB))
  have hg32 : ((-1 : K) + (p.q : K)) ≠ 0 := by
    have hp : 0 < ((1 : ℚ) + ((-1 : ℚ) * p.q)) := by
      linarith
    exact_mod_cast (show ((-1 : ℚ) + p.q) ≠ 0 by linarith)
  have hg33 : (p.q : K) ≠ 0 := by
    have hp : 0 < p.q := by
      linarith
    exact_mod_cast (show p.q ≠ 0 by linarith)
  have hn34 : (((p.q : K) ^ 2) + ((-1 : K) * (p.q : K))) ≠ 0 := by
    have h : (((1 : K) * ((-1 : K) + (p.q : K))^1) * (p.q : K)^1) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg32)) (pow_ne_zero 1 hg33))
    convert h using 1 <;> ring
  have ht35 : (((p.q : K) ^ 2) + ((-1 : K) * (p.q : K))) ^ 1 = 0 := by
    linear_combination (((((((39/16 : K) + ((-35/8 : K) * ((p.q : K) ^ 2))) + ((-35/16 : K) * ratio)) + ((385/64 : K) * (p.q : K))) + (((-245/64 : K) * ratio) * (p.q : K))) + (((175/64 : K) * ratio) * ((p.q : K) ^ 2)))) * eq24 + (((((((-1/16 : K) + ((-11/64 : K) * (p.q : K))) + ((1/8 : K) * ((p.q : K) ^ 2))) + ((1/16 : K) * ratio)) + (((-5/64 : K) * ratio) * ((p.q : K) ^ 2))) + (((7/64 : K) * ratio) * (p.q : K)))) * eq28 + ((((-3 : K) + ((-21/4 : K) * (p.q : K))) + ((15/4 : K) * ((p.q : K) ^ 2)))) * eq31
  exact False.elim (hn34 (pow_eq_zero ht35))

/-- wall. -/
private theorem leaf2 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : p.m = 0)
    (c1 : p.b = 0)
    (c2 : 0 ≤ p.q)
    (c3 : ((-1 : ℚ) + p.q) = 0) : RegularResult p := by
  have hc : InCell p.m p.b p.q regular2Basis := by
    intro v hv
    simp only [regular2Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : regular2M.value p.env = (p.m : K) := by
    change ((0 : ℚ) : K) = (p.m : K)
    exact_mod_cast (show (0 : ℚ) = p.m by linarith)
  have hbSub : regular2B.value p.env = (p.b : K) := by
    change ((0 : ℚ) : K) = (p.b : K)
    exact_mod_cast (show (0 : ℚ) = p.b by linarith)
  have hqSub : regular2Q.value p.env = (p.q : K) := by
    change ((1 : ℚ) : K) = (p.q : K)
    exact_mod_cast (show (1 : ℚ) = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub regular2S (by decide +kernel)
  change ((p.X ^ 2) + (((-1 : ℚ) : K) * (p.param 1))) = 0 at fS
  push_cast at fS
  have fW := FaceRecord.sound sys hc hmSub hbSub hqSub regular2W (by decide +kernel)
  change ((((((((((-1 : ℚ) : K) * (p.param 1)) * (p.P ^ 3)) + ((((-2 : ℚ) : K) * p.P) * (p.param 1))) + ((((6 : ℚ) : K) * p.P) * (p.X ^ 2))) + ((((3/2 : ℚ) : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((9/4 : ℚ) : K) * p.P) * (p.L ^ 2))) + (((((-13/2 : ℚ) : K) * p.L) * p.P) * p.X)) + (((((-1/4 : ℚ) : K) * p.L) * p.X) * (p.P ^ 3))) = 0 at fW
  push_cast at fW
  have fA := FaceRecord.sound sys hc hmSub hbSub hqSub regular2A (by decide +kernel)
  change (((((((((((((((-4 : ℚ) : K) * (p.P ^ 5)) * (p.X ^ 2)) + ((((-87/8 : ℚ) : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-61/8 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 3))) + ((((-35/2 : ℚ) : K) * p.P) * (p.param 1))) + ((((1/8 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 5))) + ((((5/2 : ℚ) : K) * (p.param 1)) * (p.P ^ 5))) + ((((9/4 : ℚ) : K) * (p.param 1)) * (p.P ^ 3))) + ((((89/2 : ℚ) : K) * p.P) * (p.X ^ 2))) + ((((267/16 : ℚ) : K) * p.P) * (p.L ^ 2))) + (((((1/2 : ℚ) : K) * p.L) * p.X) * (p.P ^ 5))) + (((((-375/8 : ℚ) : K) * p.L) * p.P) * p.X)) + (((((313/16 : ℚ) : K) * p.L) * p.X) * (p.P ^ 3))) = 0 at fA
  push_cast at fA
  have fB := FaceRecord.sound sys hc hmSub hbSub hqSub regular2B (by decide +kernel)
  change (((((((((((((((((p.L ^ 3) + (((-2 : ℚ) : K) * (p.X ^ 3))) + ((((1/2 : ℚ) : K) * p.L) * (p.param 1))) + ((((-77 : ℚ) : K) * (p.P ^ 2)) * (p.X ^ 3))) + ((((-5 : ℚ) : K) * p.X) * (p.L ^ 2))) + ((((-2 : ℚ) : K) * p.X) * (p.param 1))) + ((((11 : ℚ) : K) * (p.L ^ 3)) * (p.P ^ 2))) + ((((-97/8 : ℚ) : K) * (p.P ^ 4)) * (p.X ^ 3))) + ((((15/2 : ℚ) : K) * p.L) * (p.X ^ 2))) + (((((-1 : ℚ) : K) * p.X) * (p.L ^ 2)) * (p.P ^ 4))) + (((((-48 : ℚ) : K) * p.X) * (p.L ^ 2)) * (p.P ^ 2))) + (((((46 : ℚ) : K) * p.X) * (p.param 1)) * (p.P ^ 2))) + (((((-105/4 : ℚ) : K) * p.L) * (p.param 1)) * (p.P ^ 2))) + (((((-17/4 : ℚ) : K) * p.L) * (p.param 1)) * (p.P ^ 4))) + (((((15/2 : ℚ) : K) * p.L) * (p.P ^ 4)) * (p.X ^ 2))) + (((((77/8 : ℚ) : K) * p.X) * (p.param 1)) * (p.P ^ 4))) + (((((375/4 : ℚ) : K) * p.L) * (p.P ^ 2)) * (p.X ^ 2))) = 0 at fB
  push_cast at fB
  have hP0 : p.P ≠ 0 := hP (by linarith)
  have hn1 : (-1 : K) ≠ 0 := by
    have h : (-1 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol2 : (p.param 1) = ((-1 : K) * (p.X ^ 2)) / (-1 : K) := by
    apply (eq_div_iff hn1).2
    linear_combination fS
  have hs3 : (0 : K) = (-1 : K)^1 * ((p.X ^ 2) + ((-1 : K) * (p.param 1))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi4 : (0 : K) = 0 ↔ ((p.X ^ 2) + ((-1 : K) * (p.param 1))) = 0 :=
    hs3 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hs5 : (((((((-4 : K) * p.P) * (p.X ^ 2)) + (((-9/4 : K) * p.P) * (p.L ^ 2))) + (((-1/2 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((1/4 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((13/2 : K) * p.L) * p.P) * p.X)) = (-1 : K)^1 * (((((((((-1 : K) * (p.param 1)) * (p.P ^ 3)) + (((-2 : K) * p.P) * (p.param 1))) + (((6 : K) * p.P) * (p.X ^ 2))) + (((3/2 : K) * (p.P ^ 3)) * (p.X ^ 2))) + (((9/4 : K) * p.P) * (p.L ^ 2))) + ((((-13/2 : K) * p.L) * p.P) * p.X)) + ((((-1/4 : K) * p.L) * p.X) * (p.P ^ 3))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi6 : (((((((-4 : K) * p.P) * (p.X ^ 2)) + (((-9/4 : K) * p.P) * (p.L ^ 2))) + (((-1/2 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((1/4 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((13/2 : K) * p.L) * p.P) * p.X)) = 0 ↔ (((((((((-1 : K) * (p.param 1)) * (p.P ^ 3)) + (((-2 : K) * p.P) * (p.param 1))) + (((6 : K) * p.P) * (p.X ^ 2))) + (((3/2 : K) * (p.P ^ 3)) * (p.X ^ 2))) + (((9/4 : K) * p.P) * (p.L ^ 2))) + ((((-13/2 : K) * p.L) * p.P) * p.X)) + ((((-1/4 : K) * p.L) * p.X) * (p.P ^ 3))) = 0 :=
    hs5 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hs7 : (((((((((((-27 : K) * p.P) * (p.X ^ 2)) + (((-267/16 : K) * p.P) * (p.L ^ 2))) + (((-1/8 : K) * (p.L ^ 2)) * (p.P ^ 5))) + (((3/2 : K) * (p.P ^ 5)) * (p.X ^ 2))) + (((61/8 : K) * (p.L ^ 2)) * (p.P ^ 3))) + (((69/8 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-313/16 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((-1/2 : K) * p.L) * p.X) * (p.P ^ 5))) + ((((375/8 : K) * p.L) * p.P) * p.X)) = (-1 : K)^1 * ((((((((((((((-4 : K) * (p.P ^ 5)) * (p.X ^ 2)) + (((-87/8 : K) * (p.P ^ 3)) * (p.X ^ 2))) + (((-61/8 : K) * (p.L ^ 2)) * (p.P ^ 3))) + (((-35/2 : K) * p.P) * (p.param 1))) + (((1/8 : K) * (p.L ^ 2)) * (p.P ^ 5))) + (((5/2 : K) * (p.param 1)) * (p.P ^ 5))) + (((9/4 : K) * (p.param 1)) * (p.P ^ 3))) + (((89/2 : K) * p.P) * (p.X ^ 2))) + (((267/16 : K) * p.P) * (p.L ^ 2))) + ((((1/2 : K) * p.L) * p.X) * (p.P ^ 5))) + ((((-375/8 : K) * p.L) * p.P) * p.X)) + ((((313/16 : K) * p.L) * p.X) * (p.P ^ 3))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi8 : (((((((((((-27 : K) * p.P) * (p.X ^ 2)) + (((-267/16 : K) * p.P) * (p.L ^ 2))) + (((-1/8 : K) * (p.L ^ 2)) * (p.P ^ 5))) + (((3/2 : K) * (p.P ^ 5)) * (p.X ^ 2))) + (((61/8 : K) * (p.L ^ 2)) * (p.P ^ 3))) + (((69/8 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-313/16 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((-1/2 : K) * p.L) * p.X) * (p.P ^ 5))) + ((((375/8 : K) * p.L) * p.P) * p.X)) = 0 ↔ ((((((((((((((-4 : K) * (p.P ^ 5)) * (p.X ^ 2)) + (((-87/8 : K) * (p.P ^ 3)) * (p.X ^ 2))) + (((-61/8 : K) * (p.L ^ 2)) * (p.P ^ 3))) + (((-35/2 : K) * p.P) * (p.param 1))) + (((1/8 : K) * (p.L ^ 2)) * (p.P ^ 5))) + (((5/2 : K) * (p.param 1)) * (p.P ^ 5))) + (((9/4 : K) * (p.param 1)) * (p.P ^ 3))) + (((89/2 : K) * p.P) * (p.X ^ 2))) + (((267/16 : K) * p.P) * (p.L ^ 2))) + ((((1/2 : K) * p.L) * p.X) * (p.P ^ 5))) + ((((-375/8 : K) * p.L) * p.P) * p.X)) + ((((313/16 : K) * p.L) * p.X) * (p.P ^ 3))) = 0 :=
    hs7 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hs9 : ((((((((((((-1 : K) * (p.L ^ 3)) + ((4 : K) * (p.X ^ 3))) + (((-11 : K) * (p.L ^ 3)) * (p.P ^ 2))) + (((-8 : K) * p.L) * (p.X ^ 2))) + (((5 : K) * p.X) * (p.L ^ 2))) + (((31 : K) * (p.P ^ 2)) * (p.X ^ 3))) + (((5/2 : K) * (p.P ^ 4)) * (p.X ^ 3))) + ((p.X * (p.L ^ 2)) * (p.P ^ 4))) + ((((48 : K) * p.X) * (p.L ^ 2)) * (p.P ^ 2))) + ((((-135/2 : K) * p.L) * (p.P ^ 2)) * (p.X ^ 2))) + ((((-13/4 : K) * p.L) * (p.P ^ 4)) * (p.X ^ 2))) = (-1 : K)^1 * (((((((((((((((((p.L ^ 3) + ((-2 : K) * (p.X ^ 3))) + (((1/2 : K) * p.L) * (p.param 1))) + (((-77 : K) * (p.P ^ 2)) * (p.X ^ 3))) + (((-5 : K) * p.X) * (p.L ^ 2))) + (((-2 : K) * p.X) * (p.param 1))) + (((11 : K) * (p.L ^ 3)) * (p.P ^ 2))) + (((-97/8 : K) * (p.P ^ 4)) * (p.X ^ 3))) + (((15/2 : K) * p.L) * (p.X ^ 2))) + ((((-1 : K) * p.X) * (p.L ^ 2)) * (p.P ^ 4))) + ((((-48 : K) * p.X) * (p.L ^ 2)) * (p.P ^ 2))) + ((((46 : K) * p.X) * (p.param 1)) * (p.P ^ 2))) + ((((-105/4 : K) * p.L) * (p.param 1)) * (p.P ^ 2))) + ((((-17/4 : K) * p.L) * (p.param 1)) * (p.P ^ 4))) + ((((15/2 : K) * p.L) * (p.P ^ 4)) * (p.X ^ 2))) + ((((77/8 : K) * p.X) * (p.param 1)) * (p.P ^ 4))) + ((((375/4 : K) * p.L) * (p.P ^ 2)) * (p.X ^ 2))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi10 : ((((((((((((-1 : K) * (p.L ^ 3)) + ((4 : K) * (p.X ^ 3))) + (((-11 : K) * (p.L ^ 3)) * (p.P ^ 2))) + (((-8 : K) * p.L) * (p.X ^ 2))) + (((5 : K) * p.X) * (p.L ^ 2))) + (((31 : K) * (p.P ^ 2)) * (p.X ^ 3))) + (((5/2 : K) * (p.P ^ 4)) * (p.X ^ 3))) + ((p.X * (p.L ^ 2)) * (p.P ^ 4))) + ((((48 : K) * p.X) * (p.L ^ 2)) * (p.P ^ 2))) + ((((-135/2 : K) * p.L) * (p.P ^ 2)) * (p.X ^ 2))) + ((((-13/4 : K) * p.L) * (p.P ^ 4)) * (p.X ^ 2))) = 0 ↔ (((((((((((((((((p.L ^ 3) + ((-2 : K) * (p.X ^ 3))) + (((1/2 : K) * p.L) * (p.param 1))) + (((-77 : K) * (p.P ^ 2)) * (p.X ^ 3))) + (((-5 : K) * p.X) * (p.L ^ 2))) + (((-2 : K) * p.X) * (p.param 1))) + (((11 : K) * (p.L ^ 3)) * (p.P ^ 2))) + (((-97/8 : K) * (p.P ^ 4)) * (p.X ^ 3))) + (((15/2 : K) * p.L) * (p.X ^ 2))) + ((((-1 : K) * p.X) * (p.L ^ 2)) * (p.P ^ 4))) + ((((-48 : K) * p.X) * (p.L ^ 2)) * (p.P ^ 2))) + ((((46 : K) * p.X) * (p.param 1)) * (p.P ^ 2))) + ((((-105/4 : K) * p.L) * (p.param 1)) * (p.P ^ 2))) + ((((-17/4 : K) * p.L) * (p.param 1)) * (p.P ^ 4))) + ((((15/2 : K) * p.L) * (p.P ^ 4)) * (p.X ^ 2))) + ((((77/8 : K) * p.X) * (p.param 1)) * (p.P ^ 4))) + ((((375/4 : K) * p.L) * (p.P ^ 2)) * (p.X ^ 2))) = 0 :=
    hs9 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hs11 : ((-1 : K) * (p.X ^ 2)) = (-1 : K)^1 * (p.param 1) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi12 : ((-1 : K) * (p.X ^ 2)) = 0 ↔ (p.param 1) = 0 :=
    hs11 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hg13 : p.X ≠ 0 := by
    intro hz
    apply (hi12.not.mpr hh)
    calc ((-1 : K) * (p.X ^ 2)) = p.X * ((-1 : K) * p.X) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn14 : p.X ≠ 0 := by
    have h : ((1 : K) * p.X^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg13))
    convert h using 1 <;> ring
  let ratio := p.L / p.X
  have ratio_eq : p.L = ratio*p.X := (div_mul_cancel₀ p.L hn14).symm
  have hs15 : (((((((-4 : K) * p.P) * (p.X ^ 2)) + (((-1/2 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-9/4 : K) * p.P) * (ratio ^ 2)) * (p.X ^ 2))) + ((((1/4 : K) * ratio) * (p.P ^ 3)) * (p.X ^ 2))) + ((((13/2 : K) * p.P) * ratio) * (p.X ^ 2))) = (1 : K)^2 * (((((((-4 : K) * p.P) * (p.X ^ 2)) + (((-9/4 : K) * p.P) * (p.L ^ 2))) + (((-1/2 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((1/4 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((13/2 : K) * p.L) * p.P) * p.X)) := by
    rw [ratio_eq] <;> field_simp [one_ne_zero] <;> ring
  have hi16 : (((((((-4 : K) * p.P) * (p.X ^ 2)) + (((-1/2 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-9/4 : K) * p.P) * (ratio ^ 2)) * (p.X ^ 2))) + ((((1/4 : K) * ratio) * (p.P ^ 3)) * (p.X ^ 2))) + ((((13/2 : K) * p.P) * ratio) * (p.X ^ 2))) = 0 ↔ (((((((-4 : K) * p.P) * (p.X ^ 2)) + (((-9/4 : K) * p.P) * (p.L ^ 2))) + (((-1/2 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((1/4 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((13/2 : K) * p.L) * p.P) * p.X)) = 0 :=
    hs15 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 2 one_ne_zero))
  have hs17 : (((((((((((-27 : K) * p.P) * (p.X ^ 2)) + (((3/2 : K) * (p.P ^ 5)) * (p.X ^ 2))) + (((69/8 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-313/16 : K) * ratio) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-267/16 : K) * p.P) * (ratio ^ 2)) * (p.X ^ 2))) + ((((-1/2 : K) * ratio) * (p.P ^ 5)) * (p.X ^ 2))) + ((((-1/8 : K) * (p.P ^ 5)) * (ratio ^ 2)) * (p.X ^ 2))) + ((((61/8 : K) * (p.P ^ 3)) * (ratio ^ 2)) * (p.X ^ 2))) + ((((375/8 : K) * p.P) * ratio) * (p.X ^ 2))) = (1 : K)^2 * (((((((((((-27 : K) * p.P) * (p.X ^ 2)) + (((-267/16 : K) * p.P) * (p.L ^ 2))) + (((-1/8 : K) * (p.L ^ 2)) * (p.P ^ 5))) + (((3/2 : K) * (p.P ^ 5)) * (p.X ^ 2))) + (((61/8 : K) * (p.L ^ 2)) * (p.P ^ 3))) + (((69/8 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-313/16 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((-1/2 : K) * p.L) * p.X) * (p.P ^ 5))) + ((((375/8 : K) * p.L) * p.P) * p.X)) := by
    rw [ratio_eq] <;> field_simp [one_ne_zero] <;> ring
  have hi18 : (((((((((((-27 : K) * p.P) * (p.X ^ 2)) + (((3/2 : K) * (p.P ^ 5)) * (p.X ^ 2))) + (((69/8 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-313/16 : K) * ratio) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-267/16 : K) * p.P) * (ratio ^ 2)) * (p.X ^ 2))) + ((((-1/2 : K) * ratio) * (p.P ^ 5)) * (p.X ^ 2))) + ((((-1/8 : K) * (p.P ^ 5)) * (ratio ^ 2)) * (p.X ^ 2))) + ((((61/8 : K) * (p.P ^ 3)) * (ratio ^ 2)) * (p.X ^ 2))) + ((((375/8 : K) * p.P) * ratio) * (p.X ^ 2))) = 0 ↔ (((((((((((-27 : K) * p.P) * (p.X ^ 2)) + (((-267/16 : K) * p.P) * (p.L ^ 2))) + (((-1/8 : K) * (p.L ^ 2)) * (p.P ^ 5))) + (((3/2 : K) * (p.P ^ 5)) * (p.X ^ 2))) + (((61/8 : K) * (p.L ^ 2)) * (p.P ^ 3))) + (((69/8 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-313/16 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((-1/2 : K) * p.L) * p.X) * (p.P ^ 5))) + ((((375/8 : K) * p.L) * p.P) * p.X)) = 0 :=
    hs17 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 2 one_ne_zero))
  have hs19 : ((((((((((((4 : K) * (p.X ^ 3)) + (((-1 : K) * (ratio ^ 3)) * (p.X ^ 3))) + (((-8 : K) * ratio) * (p.X ^ 3))) + (((5 : K) * (ratio ^ 2)) * (p.X ^ 3))) + (((31 : K) * (p.P ^ 2)) * (p.X ^ 3))) + (((5/2 : K) * (p.P ^ 4)) * (p.X ^ 3))) + (((p.P ^ 4) * (ratio ^ 2)) * (p.X ^ 3))) + ((((-11 : K) * (p.P ^ 2)) * (ratio ^ 3)) * (p.X ^ 3))) + ((((48 : K) * (p.P ^ 2)) * (ratio ^ 2)) * (p.X ^ 3))) + ((((-135/2 : K) * ratio) * (p.P ^ 2)) * (p.X ^ 3))) + ((((-13/4 : K) * ratio) * (p.P ^ 4)) * (p.X ^ 3))) = (1 : K)^3 * ((((((((((((-1 : K) * (p.L ^ 3)) + ((4 : K) * (p.X ^ 3))) + (((-11 : K) * (p.L ^ 3)) * (p.P ^ 2))) + (((-8 : K) * p.L) * (p.X ^ 2))) + (((5 : K) * p.X) * (p.L ^ 2))) + (((31 : K) * (p.P ^ 2)) * (p.X ^ 3))) + (((5/2 : K) * (p.P ^ 4)) * (p.X ^ 3))) + ((p.X * (p.L ^ 2)) * (p.P ^ 4))) + ((((48 : K) * p.X) * (p.L ^ 2)) * (p.P ^ 2))) + ((((-135/2 : K) * p.L) * (p.P ^ 2)) * (p.X ^ 2))) + ((((-13/4 : K) * p.L) * (p.P ^ 4)) * (p.X ^ 2))) := by
    rw [ratio_eq] <;> field_simp [one_ne_zero] <;> ring
  have hi20 : ((((((((((((4 : K) * (p.X ^ 3)) + (((-1 : K) * (ratio ^ 3)) * (p.X ^ 3))) + (((-8 : K) * ratio) * (p.X ^ 3))) + (((5 : K) * (ratio ^ 2)) * (p.X ^ 3))) + (((31 : K) * (p.P ^ 2)) * (p.X ^ 3))) + (((5/2 : K) * (p.P ^ 4)) * (p.X ^ 3))) + (((p.P ^ 4) * (ratio ^ 2)) * (p.X ^ 3))) + ((((-11 : K) * (p.P ^ 2)) * (ratio ^ 3)) * (p.X ^ 3))) + ((((48 : K) * (p.P ^ 2)) * (ratio ^ 2)) * (p.X ^ 3))) + ((((-135/2 : K) * ratio) * (p.P ^ 2)) * (p.X ^ 3))) + ((((-13/4 : K) * ratio) * (p.P ^ 4)) * (p.X ^ 3))) = 0 ↔ ((((((((((((-1 : K) * (p.L ^ 3)) + ((4 : K) * (p.X ^ 3))) + (((-11 : K) * (p.L ^ 3)) * (p.P ^ 2))) + (((-8 : K) * p.L) * (p.X ^ 2))) + (((5 : K) * p.X) * (p.L ^ 2))) + (((31 : K) * (p.P ^ 2)) * (p.X ^ 3))) + (((5/2 : K) * (p.P ^ 4)) * (p.X ^ 3))) + ((p.X * (p.L ^ 2)) * (p.P ^ 4))) + ((((48 : K) * p.X) * (p.L ^ 2)) * (p.P ^ 2))) + ((((-135/2 : K) * p.L) * (p.P ^ 2)) * (p.X ^ 2))) + ((((-13/4 : K) * p.L) * (p.P ^ 4)) * (p.X ^ 2))) = 0 :=
    hs19 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 3 one_ne_zero))
  have hs21 : ((((8 : K) * (p.X ^ 2)) + (((-10 : K) * ratio) * (p.X ^ 2))) + (((3 : K) * (ratio ^ 2)) * (p.X ^ 2))) = (1 : K)^2 * ((((3 : K) * (p.L ^ 2)) + ((8 : K) * (p.X ^ 2))) + (((-10 : K) * p.L) * p.X)) := by
    rw [ratio_eq] <;> field_simp [one_ne_zero] <;> ring
  have hi22 : ((((8 : K) * (p.X ^ 2)) + (((-10 : K) * ratio) * (p.X ^ 2))) + (((3 : K) * (ratio ^ 2)) * (p.X ^ 2))) = 0 ↔ ((((3 : K) * (p.L ^ 2)) + ((8 : K) * (p.X ^ 2))) + (((-10 : K) * p.L) * p.X)) = 0 :=
    hs21 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 2 one_ne_zero))
  have hs23 : (((((8 : K) * p.X) + (((-4 : K) * ratio) * p.X)) + (((-2 : K) * p.X) * (p.P ^ 2))) + ((ratio * p.X) * (p.P ^ 2))) = (1 : K)^1 * (((((-4 : K) * p.L) + ((8 : K) * p.X)) + (p.L * (p.P ^ 2))) + (((-2 : K) * p.X) * (p.P ^ 2))) := by
    rw [ratio_eq] <;> field_simp [one_ne_zero] <;> ring
  have hi24 : (((((8 : K) * p.X) + (((-4 : K) * ratio) * p.X)) + (((-2 : K) * p.X) * (p.P ^ 2))) + ((ratio * p.X) * (p.P ^ 2))) = 0 ↔ (((((-4 : K) * p.L) + ((8 : K) * p.X)) + (p.L * (p.P ^ 2))) + (((-2 : K) * p.X) * (p.P ^ 2))) = 0 :=
    hs23 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 one_ne_zero))
  have hg25 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg26 : p.X ≠ 0 := by
    intro hz
    apply (hi12.not.mpr hh)
    calc ((-1 : K) * (p.X ^ 2)) = p.X * ((-1 : K) * p.X) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn27 : (((1/4 : K) * p.P) * (p.X ^ 2)) ≠ 0 := by
    have h : (((1/4 : K) * p.P^1) * p.X^2) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg25)) (pow_ne_zero 2 hg26))
    convert h using 1 <;> ring
  have eq28 : (((((-16 : K) + ((-9 : K) * (ratio ^ 2))) + ((-2 : K) * (p.P ^ 2))) + ((26 : K) * ratio)) + (ratio * (p.P ^ 2))) = 0 := by
    apply (mul_eq_zero.mp (_ : (((1/4 : K) * p.P) * (p.X ^ 2)) * (((((-16 : K) + ((-9 : K) * (ratio ^ 2))) + ((-2 : K) * (p.P ^ 2))) + ((26 : K) * ratio)) + (ratio * (p.P ^ 2))) = 0)).resolve_left hn27
    linear_combination (hi16.2 (hi6.2 fW))
  have hg29 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg30 : p.X ≠ 0 := by
    intro hz
    apply (hi12.not.mpr hh)
    calc ((-1 : K) * (p.X ^ 2)) = p.X * ((-1 : K) * p.X) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn31 : (((-1/16 : K) * p.P) * (p.X ^ 2)) ≠ 0 := by
    have h : (((-1/16 : K) * p.P^1) * p.X^2) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg29)) (pow_ne_zero 2 hg30))
    convert h using 1 <;> ring
  have eq32 : (((((((((432 : K) + ((-750 : K) * ratio)) + ((-138 : K) * (p.P ^ 2))) + ((-24 : K) * (p.P ^ 4))) + ((267 : K) * (ratio ^ 2))) + (((-122 : K) * (p.P ^ 2)) * (ratio ^ 2))) + (((2 : K) * (p.P ^ 4)) * (ratio ^ 2))) + (((8 : K) * ratio) * (p.P ^ 4))) + (((313 : K) * ratio) * (p.P ^ 2))) = 0 := by
    apply (mul_eq_zero.mp (_ : (((-1/16 : K) * p.P) * (p.X ^ 2)) * (((((((((432 : K) + ((-750 : K) * ratio)) + ((-138 : K) * (p.P ^ 2))) + ((-24 : K) * (p.P ^ 4))) + ((267 : K) * (ratio ^ 2))) + (((-122 : K) * (p.P ^ 2)) * (ratio ^ 2))) + (((2 : K) * (p.P ^ 4)) * (ratio ^ 2))) + (((8 : K) * ratio) * (p.P ^ 4))) + (((313 : K) * ratio) * (p.P ^ 2))) = 0)).resolve_left hn31
    linear_combination (hi18.2 (hi8.2 fA))
  have hg33 : p.X ≠ 0 := by
    intro hz
    apply (hi12.not.mpr hh)
    calc ((-1 : K) * (p.X ^ 2)) = p.X * ((-1 : K) * p.X) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn34 : ((1/4 : K) * (p.X ^ 3)) ≠ 0 := by
    have h : ((1/4 : K) * p.X^3) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 3 hg33))
    convert h using 1 <;> ring
  have eq35 : (((((((((((16 : K) + ((-32 : K) * ratio)) + ((-4 : K) * (ratio ^ 3))) + ((10 : K) * (p.P ^ 4))) + ((20 : K) * (ratio ^ 2))) + ((124 : K) * (p.P ^ 2))) + (((-270 : K) * ratio) * (p.P ^ 2))) + (((-44 : K) * (p.P ^ 2)) * (ratio ^ 3))) + (((-13 : K) * ratio) * (p.P ^ 4))) + (((4 : K) * (p.P ^ 4)) * (ratio ^ 2))) + (((192 : K) * (p.P ^ 2)) * (ratio ^ 2))) = 0 := by
    apply (mul_eq_zero.mp (_ : ((1/4 : K) * (p.X ^ 3)) * (((((((((((16 : K) + ((-32 : K) * ratio)) + ((-4 : K) * (ratio ^ 3))) + ((10 : K) * (p.P ^ 4))) + ((20 : K) * (ratio ^ 2))) + ((124 : K) * (p.P ^ 2))) + (((-270 : K) * ratio) * (p.P ^ 2))) + (((-44 : K) * (p.P ^ 2)) * (ratio ^ 3))) + (((-13 : K) * ratio) * (p.P ^ 4))) + (((4 : K) * (p.P ^ 4)) * (ratio ^ 2))) + (((192 : K) * (p.P ^ 2)) * (ratio ^ 2))) = 0)).resolve_left hn34
    linear_combination (hi20.2 (hi10.2 fB))
  have ht36 : (0 : K) ^ 1 = 0 := by
    ring
  have ht37 : ((((8 : K) * (p.X ^ 2)) + (((-10 : K) * ratio) * (p.X ^ 2))) + (((3 : K) * (ratio ^ 2)) * (p.X ^ 2))) ^ 1 = 0 := by
    linear_combination ((((((((-7769/2100 : K) * (p.X ^ 2)) + (((-34/525 : K) * (ratio ^ 2)) * (p.X ^ 2))) + (((362/175 : K) * ratio) * (p.X ^ 2))) + (((1357/1050 : K) * (p.P ^ 2)) * (p.X ^ 2))) + ((((-374/525 : K) * (p.P ^ 2)) * (ratio ^ 2)) * (p.X ^ 2))) + ((((148/525 : K) * ratio) * (p.P ^ 2)) * (p.X ^ 2)))) * eq28 + ((((-247/2100 : K) * (p.X ^ 2)) + (((34/525 : K) * ratio) * (p.X ^ 2)))) * eq32 + ((((-1/42 : K) * (p.X ^ 2)) + (((51/350 : K) * ratio) * (p.X ^ 2)))) * eq35
  have ht38 : (((((8 : K) * p.X) + (((-4 : K) * ratio) * p.X)) + (((-2 : K) * p.X) * (p.P ^ 2))) + ((ratio * p.X) * (p.P ^ 2))) ^ 1 = 0 := by
    linear_combination ((((((((-7069/700 : K) * p.X) + (((-34/175 : K) * p.X) * (ratio ^ 2))) + (((1086/175 : K) * ratio) * p.X)) + (((1357/350 : K) * p.X) * (p.P ^ 2))) + ((((-374/175 : K) * p.X) * (p.P ^ 2)) * (ratio ^ 2))) + ((((148/175 : K) * ratio) * p.X) * (p.P ^ 2)))) * eq28 + ((((-247/700 : K) * p.X) + (((34/175 : K) * ratio) * p.X))) * eq32 + ((((-1/14 : K) * p.X) + (((153/350 : K) * ratio) * p.X))) * eq35
  have target39 : ((p.X ^ 2) + ((-1 : K) * (p.param 1))) = 0 := by
    linear_combination (hi4.1 (pow_eq_zero ht36))
  have target40 : ((p.L + ((-2 : K) * p.X)) * (((-4 : K) * p.X) + ((3 : K) * p.L))) = 0 := by
    linear_combination (hi22.1 (pow_eq_zero ht37))
  have target41 : (((-4 : K) + (p.P ^ 2)) * (p.L + ((-2 : K) * p.X))) = 0 := by
    linear_combination (hi24.1 (pow_eq_zero ht38))
  refine Or.inr ⟨by linarith, (by linear_combination target39), (by linear_combination target40), (by linear_combination target41)⟩

/-- above wall. -/
private theorem leaf3 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : p.m = 0)
    (c1 : p.b = 0)
    (c2 : 0 ≤ p.q)
    (c3 : 0 < ((-1 : ℚ) + p.q))
    (c4 : 0 < ((2 : ℚ) + ((-1 : ℚ) * p.q))) : RegularResult p := by
  have hc : InCell p.m p.b p.q regular3Basis := by
    intro v hv
    simp only [regular3Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : regular3M.value p.env = (p.m : K) := by
    change ((0 : ℚ) : K) = (p.m : K)
    exact_mod_cast (show (0 : ℚ) = p.m by linarith)
  have hbSub : regular3B.value p.env = (p.b : K) := by
    change ((0 : ℚ) : K) = (p.b : K)
    exact_mod_cast (show (0 : ℚ) = p.b by linarith)
  have hqSub : regular3Q.value p.env = (p.q : K) := by
    change (p.q : K) = (p.q : K)
    exact_mod_cast (show p.q = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub regular3S (by decide +kernel)
  change ((p.X ^ 2) + (((-1 : ℚ) : K) * (p.param 1))) = 0 at fS
  push_cast at fS
  have fF := FaceRecord.sound sys hc hmSub hbSub hqSub regular3F (by decide +kernel)
  change (((((((((1/32 : ℚ) : K) * (p.P ^ 2)) * (p.X ^ 2)) + ((((1/64 : ℚ) : K) * (p.param 1)) * (p.P ^ 2))) + (((((-1/32 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.q : K) ^ 2))) + (((((-1/64 : ℚ) : K) * p.L) * p.X) * (p.P ^ 2))) + (((((1/32 : ℚ) : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 2))) + ((((((-5/64 : ℚ) : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 2))) = 0 at fF
  push_cast at fF
  have fW := FaceRecord.sound sys hc hmSub hbSub hqSub regular3W (by decide +kernel)
  change (((((((((-1 : ℚ) : K) * (p.param 1)) * (p.P ^ 3)) + ((((3/2 : ℚ) : K) * (p.P ^ 3)) * (p.X ^ 2))) + (((p.L ^ 2) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + (((((1/2 : ℚ) : K) * p.L) * p.X) * (p.P ^ 3))) + (((((-1 : ℚ) : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((((-3/4 : ℚ) : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 3))) = 0 at fW
  push_cast at fW
  have fA := FaceRecord.sound sys hc hmSub hbSub hqSub regular3A (by decide +kernel)
  change ((((((((((-1 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 5)) + ((((-4 : ℚ) : K) * (p.P ^ 5)) * (p.X ^ 2))) + ((((5/2 : ℚ) : K) * (p.param 1)) * (p.P ^ 5))) + (((((-29/8 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 5)) * ((p.q : K) ^ 2))) + (((((-1/2 : ℚ) : K) * p.L) * p.X) * (p.P ^ 5))) + (((((19/4 : ℚ) : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 5))) + (((p.L * p.X) * (p.q : K)) * (p.P ^ 5))) = 0 at fA
  push_cast at fA
  have hP0 : p.P ≠ 0 := hP (by linarith)
  have hn1 : (-1 : K) ≠ 0 := by
    have h : (-1 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol2 : (p.param 1) = ((-1 : K) * (p.X ^ 2)) / (-1 : K) := by
    apply (eq_div_iff hn1).2
    linear_combination fS
  have hs3 : (0 : K) = (-1 : K)^1 * ((p.X ^ 2) + ((-1 : K) * (p.param 1))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi4 : (0 : K) = 0 ↔ ((p.X ^ 2) + ((-1 : K) * (p.param 1))) = 0 :=
    hs3 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hs5 : (((((((-3/64 : K) * (p.P ^ 2)) * (p.X ^ 2)) + ((((-1/32 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 2))) + ((((1/32 : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.q : K) ^ 2))) + ((((1/64 : K) * p.L) * p.X) * (p.P ^ 2))) + (((((5/64 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 2))) = (-1 : K)^1 * ((((((((1/32 : K) * (p.P ^ 2)) * (p.X ^ 2)) + (((1/64 : K) * (p.param 1)) * (p.P ^ 2))) + ((((-1/32 : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.q : K) ^ 2))) + ((((-1/64 : K) * p.L) * p.X) * (p.P ^ 2))) + ((((1/32 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 2))) + (((((-5/64 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 2))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi6 : (((((((-3/64 : K) * (p.P ^ 2)) * (p.X ^ 2)) + ((((-1/32 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 2))) + ((((1/32 : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.q : K) ^ 2))) + ((((1/64 : K) * p.L) * p.X) * (p.P ^ 2))) + (((((5/64 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 2))) = 0 ↔ ((((((((1/32 : K) * (p.P ^ 2)) * (p.X ^ 2)) + (((1/64 : K) * (p.param 1)) * (p.P ^ 2))) + ((((-1/32 : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.q : K) ^ 2))) + ((((-1/64 : K) * p.L) * p.X) * (p.P ^ 2))) + ((((1/32 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 2))) + (((((-5/64 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 2))) = 0 :=
    hs5 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hs7 : (((((((-1/2 : K) * (p.P ^ 3)) * (p.X ^ 2)) + (((p.q : K) * (p.L ^ 2)) * (p.P ^ 3))) + ((((-1 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((-1/2 : K) * p.L) * p.X) * (p.P ^ 3))) + (((((3/4 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 3))) = (-1 : K)^1 * ((((((((-1 : K) * (p.param 1)) * (p.P ^ 3)) + (((3/2 : K) * (p.P ^ 3)) * (p.X ^ 2))) + (((p.L ^ 2) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((1/2 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((-1 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + (((((-3/4 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 3))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi8 : (((((((-1/2 : K) * (p.P ^ 3)) * (p.X ^ 2)) + (((p.q : K) * (p.L ^ 2)) * (p.P ^ 3))) + ((((-1 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((-1/2 : K) * p.L) * p.X) * (p.P ^ 3))) + (((((3/4 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 3))) = 0 ↔ ((((((((-1 : K) * (p.param 1)) * (p.P ^ 3)) + (((3/2 : K) * (p.P ^ 3)) * (p.X ^ 2))) + (((p.L ^ 2) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((1/2 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((-1 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + (((((-3/4 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 3))) = 0 :=
    hs7 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hs9 : (((((((p.L ^ 2) * (p.P ^ 5)) + (((3/2 : K) * (p.P ^ 5)) * (p.X ^ 2))) + ((((1/2 : K) * p.L) * p.X) * (p.P ^ 5))) + ((((-19/4 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 5))) + ((((29/8 : K) * (p.L ^ 2)) * (p.P ^ 5)) * ((p.q : K) ^ 2))) + (((((-1 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 5))) = (-1 : K)^1 * (((((((((-1 : K) * (p.L ^ 2)) * (p.P ^ 5)) + (((-4 : K) * (p.P ^ 5)) * (p.X ^ 2))) + (((5/2 : K) * (p.param 1)) * (p.P ^ 5))) + ((((-29/8 : K) * (p.L ^ 2)) * (p.P ^ 5)) * ((p.q : K) ^ 2))) + ((((-1/2 : K) * p.L) * p.X) * (p.P ^ 5))) + ((((19/4 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 5))) + (((p.L * p.X) * (p.q : K)) * (p.P ^ 5))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi10 : (((((((p.L ^ 2) * (p.P ^ 5)) + (((3/2 : K) * (p.P ^ 5)) * (p.X ^ 2))) + ((((1/2 : K) * p.L) * p.X) * (p.P ^ 5))) + ((((-19/4 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 5))) + ((((29/8 : K) * (p.L ^ 2)) * (p.P ^ 5)) * ((p.q : K) ^ 2))) + (((((-1 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 5))) = 0 ↔ (((((((((-1 : K) * (p.L ^ 2)) * (p.P ^ 5)) + (((-4 : K) * (p.P ^ 5)) * (p.X ^ 2))) + (((5/2 : K) * (p.param 1)) * (p.P ^ 5))) + ((((-29/8 : K) * (p.L ^ 2)) * (p.P ^ 5)) * ((p.q : K) ^ 2))) + ((((-1/2 : K) * p.L) * p.X) * (p.P ^ 5))) + ((((19/4 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 5))) + (((p.L * p.X) * (p.q : K)) * (p.P ^ 5))) = 0 :=
    hs9 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hs11 : ((-1 : K) * (p.X ^ 2)) = (-1 : K)^1 * (p.param 1) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi12 : ((-1 : K) * (p.X ^ 2)) = 0 ↔ (p.param 1) = 0 :=
    hs11 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hg13 : p.X ≠ 0 := by
    intro hz
    apply (hi12.not.mpr hh)
    calc ((-1 : K) * (p.X ^ 2)) = p.X * ((-1 : K) * p.X) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn14 : p.X ≠ 0 := by
    have h : ((1 : K) * p.X^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg13))
    convert h using 1 <;> ring
  let ratio := p.L / p.X
  have ratio_eq : p.L = ratio*p.X := (div_mul_cancel₀ p.L hn14).symm
  have hs15 : (((((((-3/64 : K) * (p.P ^ 2)) * (p.X ^ 2)) + ((((1/64 : K) * ratio) * (p.P ^ 2)) * (p.X ^ 2))) + (((((-1/32 : K) * (p.q : K)) * (p.P ^ 2)) * (ratio ^ 2)) * (p.X ^ 2))) + (((((1/32 : K) * (p.P ^ 2)) * (ratio ^ 2)) * (p.X ^ 2)) * ((p.q : K) ^ 2))) + (((((5/64 : K) * ratio) * (p.q : K)) * (p.P ^ 2)) * (p.X ^ 2))) = (1 : K)^2 * (((((((-3/64 : K) * (p.P ^ 2)) * (p.X ^ 2)) + ((((-1/32 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 2))) + ((((1/32 : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.q : K) ^ 2))) + ((((1/64 : K) * p.L) * p.X) * (p.P ^ 2))) + (((((5/64 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 2))) := by
    rw [ratio_eq] <;> field_simp [one_ne_zero] <;> ring
  have hi16 : (((((((-3/64 : K) * (p.P ^ 2)) * (p.X ^ 2)) + ((((1/64 : K) * ratio) * (p.P ^ 2)) * (p.X ^ 2))) + (((((-1/32 : K) * (p.q : K)) * (p.P ^ 2)) * (ratio ^ 2)) * (p.X ^ 2))) + (((((1/32 : K) * (p.P ^ 2)) * (ratio ^ 2)) * (p.X ^ 2)) * ((p.q : K) ^ 2))) + (((((5/64 : K) * ratio) * (p.q : K)) * (p.P ^ 2)) * (p.X ^ 2))) = 0 ↔ (((((((-3/64 : K) * (p.P ^ 2)) * (p.X ^ 2)) + ((((-1/32 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 2))) + ((((1/32 : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.q : K) ^ 2))) + ((((1/64 : K) * p.L) * p.X) * (p.P ^ 2))) + (((((5/64 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 2))) = 0 :=
    hs15 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 2 one_ne_zero))
  have hs17 : (((((((-1/2 : K) * (p.P ^ 3)) * (p.X ^ 2)) + ((((-1/2 : K) * ratio) * (p.P ^ 3)) * (p.X ^ 2))) + ((((p.q : K) * (p.P ^ 3)) * (ratio ^ 2)) * (p.X ^ 2))) + (((((-1 : K) * (p.P ^ 3)) * (ratio ^ 2)) * (p.X ^ 2)) * ((p.q : K) ^ 2))) + (((((3/4 : K) * ratio) * (p.q : K)) * (p.P ^ 3)) * (p.X ^ 2))) = (1 : K)^2 * (((((((-1/2 : K) * (p.P ^ 3)) * (p.X ^ 2)) + (((p.q : K) * (p.L ^ 2)) * (p.P ^ 3))) + ((((-1 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((-1/2 : K) * p.L) * p.X) * (p.P ^ 3))) + (((((3/4 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 3))) := by
    rw [ratio_eq] <;> field_simp [one_ne_zero] <;> ring
  have hi18 : (((((((-1/2 : K) * (p.P ^ 3)) * (p.X ^ 2)) + ((((-1/2 : K) * ratio) * (p.P ^ 3)) * (p.X ^ 2))) + ((((p.q : K) * (p.P ^ 3)) * (ratio ^ 2)) * (p.X ^ 2))) + (((((-1 : K) * (p.P ^ 3)) * (ratio ^ 2)) * (p.X ^ 2)) * ((p.q : K) ^ 2))) + (((((3/4 : K) * ratio) * (p.q : K)) * (p.P ^ 3)) * (p.X ^ 2))) = 0 ↔ (((((((-1/2 : K) * (p.P ^ 3)) * (p.X ^ 2)) + (((p.q : K) * (p.L ^ 2)) * (p.P ^ 3))) + ((((-1 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((-1/2 : K) * p.L) * p.X) * (p.P ^ 3))) + (((((3/4 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 3))) = 0 :=
    hs17 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 2 one_ne_zero))
  have hs19 : ((((((((3/2 : K) * (p.P ^ 5)) * (p.X ^ 2)) + (((p.P ^ 5) * (ratio ^ 2)) * (p.X ^ 2))) + ((((1/2 : K) * ratio) * (p.P ^ 5)) * (p.X ^ 2))) + (((((-1 : K) * ratio) * (p.q : K)) * (p.P ^ 5)) * (p.X ^ 2))) + (((((-19/4 : K) * (p.q : K)) * (p.P ^ 5)) * (ratio ^ 2)) * (p.X ^ 2))) + (((((29/8 : K) * (p.P ^ 5)) * (ratio ^ 2)) * (p.X ^ 2)) * ((p.q : K) ^ 2))) = (1 : K)^2 * (((((((p.L ^ 2) * (p.P ^ 5)) + (((3/2 : K) * (p.P ^ 5)) * (p.X ^ 2))) + ((((1/2 : K) * p.L) * p.X) * (p.P ^ 5))) + ((((-19/4 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 5))) + ((((29/8 : K) * (p.L ^ 2)) * (p.P ^ 5)) * ((p.q : K) ^ 2))) + (((((-1 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 5))) := by
    rw [ratio_eq] <;> field_simp [one_ne_zero] <;> ring
  have hi20 : ((((((((3/2 : K) * (p.P ^ 5)) * (p.X ^ 2)) + (((p.P ^ 5) * (ratio ^ 2)) * (p.X ^ 2))) + ((((1/2 : K) * ratio) * (p.P ^ 5)) * (p.X ^ 2))) + (((((-1 : K) * ratio) * (p.q : K)) * (p.P ^ 5)) * (p.X ^ 2))) + (((((-19/4 : K) * (p.q : K)) * (p.P ^ 5)) * (ratio ^ 2)) * (p.X ^ 2))) + (((((29/8 : K) * (p.P ^ 5)) * (ratio ^ 2)) * (p.X ^ 2)) * ((p.q : K) ^ 2))) = 0 ↔ (((((((p.L ^ 2) * (p.P ^ 5)) + (((3/2 : K) * (p.P ^ 5)) * (p.X ^ 2))) + ((((1/2 : K) * p.L) * p.X) * (p.P ^ 5))) + ((((-19/4 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 5))) + ((((29/8 : K) * (p.L ^ 2)) * (p.P ^ 5)) * ((p.q : K) ^ 2))) + (((((-1 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 5))) = 0 :=
    hs19 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 2 one_ne_zero))
  have hg21 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg22 : p.X ≠ 0 := by
    intro hz
    apply (hi12.not.mpr hh)
    calc ((-1 : K) * (p.X ^ 2)) = p.X * ((-1 : K) * p.X) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn23 : (((1/64 : K) * (p.P ^ 2)) * (p.X ^ 2)) ≠ 0 := by
    have h : (((1/64 : K) * p.P^2) * p.X^2) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 2 hg21)) (pow_ne_zero 2 hg22))
    convert h using 1 <;> ring
  have eq24 : (((((-3 : K) + ratio) + (((-2 : K) * (p.q : K)) * (ratio ^ 2))) + (((2 : K) * (ratio ^ 2)) * ((p.q : K) ^ 2))) + (((5 : K) * ratio) * (p.q : K))) = 0 := by
    apply (mul_eq_zero.mp (_ : (((1/64 : K) * (p.P ^ 2)) * (p.X ^ 2)) * (((((-3 : K) + ratio) + (((-2 : K) * (p.q : K)) * (ratio ^ 2))) + (((2 : K) * (ratio ^ 2)) * ((p.q : K) ^ 2))) + (((5 : K) * ratio) * (p.q : K))) = 0)).resolve_left hn23
    linear_combination (hi16.2 (hi6.2 fF))
  have hg25 : p.X ≠ 0 := by
    intro hz
    apply (hi12.not.mpr hh)
    calc ((-1 : K) * (p.X ^ 2)) = p.X * ((-1 : K) * p.X) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg26 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn27 : (((-1/4 : K) * (p.P ^ 3)) * (p.X ^ 2)) ≠ 0 := by
    have h : (((-1/4 : K) * p.X^2) * p.P^3) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 2 hg25)) (pow_ne_zero 3 hg26))
    convert h using 1 <;> ring
  have eq28 : (((((2 : K) + ((2 : K) * ratio)) + (((-4 : K) * (p.q : K)) * (ratio ^ 2))) + (((-3 : K) * ratio) * (p.q : K))) + (((4 : K) * (ratio ^ 2)) * ((p.q : K) ^ 2))) = 0 := by
    apply (mul_eq_zero.mp (_ : (((-1/4 : K) * (p.P ^ 3)) * (p.X ^ 2)) * (((((2 : K) + ((2 : K) * ratio)) + (((-4 : K) * (p.q : K)) * (ratio ^ 2))) + (((-3 : K) * ratio) * (p.q : K))) + (((4 : K) * (ratio ^ 2)) * ((p.q : K) ^ 2))) = 0)).resolve_left hn27
    linear_combination (hi18.2 (hi8.2 fW))
  have hg29 : p.X ≠ 0 := by
    intro hz
    apply (hi12.not.mpr hh)
    calc ((-1 : K) * (p.X ^ 2)) = p.X * ((-1 : K) * p.X) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg30 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn31 : (((1/8 : K) * (p.P ^ 5)) * (p.X ^ 2)) ≠ 0 := by
    have h : (((1/8 : K) * p.X^2) * p.P^5) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 2 hg29)) (pow_ne_zero 5 hg30))
    convert h using 1 <;> ring
  have eq32 : ((((((12 : K) + ((4 : K) * ratio)) + ((8 : K) * (ratio ^ 2))) + (((-38 : K) * (p.q : K)) * (ratio ^ 2))) + (((-8 : K) * ratio) * (p.q : K))) + (((29 : K) * (ratio ^ 2)) * ((p.q : K) ^ 2))) = 0 := by
    apply (mul_eq_zero.mp (_ : (((1/8 : K) * (p.P ^ 5)) * (p.X ^ 2)) * ((((((12 : K) + ((4 : K) * ratio)) + ((8 : K) * (ratio ^ 2))) + (((-38 : K) * (p.q : K)) * (ratio ^ 2))) + (((-8 : K) * ratio) * (p.q : K))) + (((29 : K) * (ratio ^ 2)) * ((p.q : K) ^ 2))) = 0)).resolve_left hn31
    linear_combination (hi20.2 (hi10.2 fA))
  have hn33 : (1 : K) ≠ 0 := by
    have h : (1 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have ht34 : (1 : K) ^ 1 = 0 := by
    linear_combination ((((((((-334807/1210788 : K) + ((338/14985 : K) * (ratio ^ 2))) + ((56615/302697 : K) * (p.q : K))) + ((566657/2017980 : K) * ratio)) + (((-622765/605394 : K) * ratio) * ((p.q : K) ^ 2))) + (((22646/302697 : K) * (p.q : K)) * (ratio ^ 2))) + (((1582373/2421576 : K) * ratio) * (p.q : K)))) * eq24 + ((((((((1033957/2017980 : K) + ((-169/14985 : K) * (ratio ^ 2))) + ((11323/5454 : K) * (p.q : K))) + ((152945/807192 : K) * ratio)) + (((-7156097/24215760 : K) * ratio) * (p.q : K))) + (((-1823003/605394 : K) * ratio) * ((p.q : K) ^ 2))) + (((-11323/302697 : K) * (p.q : K)) * (ratio ^ 2)))) * eq28 + (((((-17069/239760 : K) + ((-90584/302697 : K) * (p.q : K))) + (((2197/14985 : K) * ratio) * (p.q : K))) + (((147199/302697 : K) * ratio) * ((p.q : K) ^ 2)))) * eq32
  exact False.elim (hn33 (pow_eq_zero ht34))

/-- slope tie. -/
private theorem leaf4 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : p.m = 0)
    (c1 : p.b = 0)
    (c2 : 0 ≤ p.q)
    (c3 : 0 < ((-1 : ℚ) + p.q))
    (c4 : ((-2 : ℚ) + p.q) = 0) : RegularResult p := by
  have hc : InCell p.m p.b p.q regular4Basis := by
    intro v hv
    simp only [regular4Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : regular4M.value p.env = (p.m : K) := by
    change ((0 : ℚ) : K) = (p.m : K)
    exact_mod_cast (show (0 : ℚ) = p.m by linarith)
  have hbSub : regular4B.value p.env = (p.b : K) := by
    change ((0 : ℚ) : K) = (p.b : K)
    exact_mod_cast (show (0 : ℚ) = p.b by linarith)
  have hqSub : regular4Q.value p.env = (p.q : K) := by
    change ((2 : ℚ) : K) = (p.q : K)
    exact_mod_cast (show (2 : ℚ) = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub regular4S (by decide +kernel)
  change (((p.X ^ 2) + (((-1 : ℚ) : K) * (p.param 1))) + ((((1/2 : ℚ) : K) * p.P) * (p.param 0))) = 0 at fS
  push_cast at fS
  have fF := FaceRecord.sound sys hc hmSub hbSub hqSub regular4F (by decide +kernel)
  change ((((((((-1/16 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 2)) + ((((1/32 : ℚ) : K) * (p.P ^ 2)) * (p.X ^ 2))) + ((((1/64 : ℚ) : K) * (p.param 1)) * (p.P ^ 2))) + ((((3/128 : ℚ) : K) * (p.param 0)) * (p.P ^ 3))) + (((((-11/64 : ℚ) : K) * p.L) * p.X) * (p.P ^ 2))) = 0 at fF
  push_cast at fF
  have fW := FaceRecord.sound sys hc hmSub hbSub hqSub regular4W (by decide +kernel)
  change ((((((((1/2 : ℚ) : K) * (p.param 0)) * (p.P ^ 4)) + ((((-1 : ℚ) : K) * (p.param 1)) * (p.P ^ 3))) + ((((2 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 3))) + ((((3/2 : ℚ) : K) * (p.P ^ 3)) * (p.X ^ 2))) + (((((-1 : ℚ) : K) * p.L) * p.X) * (p.P ^ 3))) = 0 at fW
  push_cast at fW
  have fA := FaceRecord.sound sys hc hmSub hbSub hqSub regular4A (by decide +kernel)
  change ((((((((-6 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 5)) + ((((-4 : ℚ) : K) * (p.P ^ 5)) * (p.X ^ 2))) + ((((-7/4 : ℚ) : K) * (p.param 0)) * (p.P ^ 6))) + ((((5/2 : ℚ) : K) * (p.param 1)) * (p.P ^ 5))) + (((((3/2 : ℚ) : K) * p.L) * p.X) * (p.P ^ 5))) = 0 at fA
  push_cast at fA
  have hP0 : p.P ≠ 0 := hP (by linarith)
  have hn1 : (1/2 : K) ≠ 0 := by
    have h : (1/2 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have eq2 : ((((-2 : K) * (p.param 1)) + ((2 : K) * (p.X ^ 2))) + (p.P * (p.param 0))) = 0 := by
    apply (mul_eq_zero.mp (_ : (1/2 : K) * ((((-2 : K) * (p.param 1)) + ((2 : K) * (p.X ^ 2))) + (p.P * (p.param 0))) = 0)).resolve_left hn1
    linear_combination fS
  have hn3 : (-2 : K) ≠ 0 := by
    have h : (-2 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol4 : (p.param 1) = (((-2 : K) * (p.X ^ 2)) + (((-1 : K) * p.P) * (p.param 0))) / (-2 : K) := by
    apply (eq_div_iff hn3).2
    linear_combination eq2
  have hs5 : (0 : K) = (-2 : K)^1 * ((((-2 : K) * (p.param 1)) + ((2 : K) * (p.X ^ 2))) + (p.P * (p.param 0))) := by
    rw [sol4] <;> field_simp [hn3] <;> ring
  have hi6 : (0 : K) = 0 ↔ ((((-2 : K) * (p.param 1)) + ((2 : K) * (p.X ^ 2))) + (p.P * (p.param 0))) = 0 :=
    hs5 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn3))
  have hs7 : ((((((-3/32 : K) * (p.P ^ 2)) * (p.X ^ 2)) + (((-1/16 : K) * (p.param 0)) * (p.P ^ 3))) + (((1/8 : K) * (p.L ^ 2)) * (p.P ^ 2))) + ((((11/32 : K) * p.L) * p.X) * (p.P ^ 2))) = (-2 : K)^1 * (((((((-1/16 : K) * (p.L ^ 2)) * (p.P ^ 2)) + (((1/32 : K) * (p.P ^ 2)) * (p.X ^ 2))) + (((1/64 : K) * (p.param 1)) * (p.P ^ 2))) + (((3/128 : K) * (p.param 0)) * (p.P ^ 3))) + ((((-11/64 : K) * p.L) * p.X) * (p.P ^ 2))) := by
    rw [sol4] <;> field_simp [hn3] <;> ring
  have hi8 : ((((((-3/32 : K) * (p.P ^ 2)) * (p.X ^ 2)) + (((-1/16 : K) * (p.param 0)) * (p.P ^ 3))) + (((1/8 : K) * (p.L ^ 2)) * (p.P ^ 2))) + ((((11/32 : K) * p.L) * p.X) * (p.P ^ 2))) = 0 ↔ (((((((-1/16 : K) * (p.L ^ 2)) * (p.P ^ 2)) + (((1/32 : K) * (p.P ^ 2)) * (p.X ^ 2))) + (((1/64 : K) * (p.param 1)) * (p.P ^ 2))) + (((3/128 : K) * (p.param 0)) * (p.P ^ 3))) + ((((-11/64 : K) * p.L) * p.X) * (p.P ^ 2))) = 0 :=
    hs7 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn3))
  have hs9 : (((((-1 : K) * (p.P ^ 3)) * (p.X ^ 2)) + (((-4 : K) * (p.L ^ 2)) * (p.P ^ 3))) + ((((2 : K) * p.L) * p.X) * (p.P ^ 3))) = (-2 : K)^1 * (((((((1/2 : K) * (p.param 0)) * (p.P ^ 4)) + (((-1 : K) * (p.param 1)) * (p.P ^ 3))) + (((2 : K) * (p.L ^ 2)) * (p.P ^ 3))) + (((3/2 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-1 : K) * p.L) * p.X) * (p.P ^ 3))) := by
    rw [sol4] <;> field_simp [hn3] <;> ring
  have hi10 : (((((-1 : K) * (p.P ^ 3)) * (p.X ^ 2)) + (((-4 : K) * (p.L ^ 2)) * (p.P ^ 3))) + ((((2 : K) * p.L) * p.X) * (p.P ^ 3))) = 0 ↔ (((((((1/2 : K) * (p.param 0)) * (p.P ^ 4)) + (((-1 : K) * (p.param 1)) * (p.P ^ 3))) + (((2 : K) * (p.L ^ 2)) * (p.P ^ 3))) + (((3/2 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-1 : K) * p.L) * p.X) * (p.P ^ 3))) = 0 :=
    hs9 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn3))
  have hs11 : (((((p.param 0) * (p.P ^ 6)) + (((3 : K) * (p.P ^ 5)) * (p.X ^ 2))) + (((12 : K) * (p.L ^ 2)) * (p.P ^ 5))) + ((((-3 : K) * p.L) * p.X) * (p.P ^ 5))) = (-2 : K)^1 * (((((((-6 : K) * (p.L ^ 2)) * (p.P ^ 5)) + (((-4 : K) * (p.P ^ 5)) * (p.X ^ 2))) + (((-7/4 : K) * (p.param 0)) * (p.P ^ 6))) + (((5/2 : K) * (p.param 1)) * (p.P ^ 5))) + ((((3/2 : K) * p.L) * p.X) * (p.P ^ 5))) := by
    rw [sol4] <;> field_simp [hn3] <;> ring
  have hi12 : (((((p.param 0) * (p.P ^ 6)) + (((3 : K) * (p.P ^ 5)) * (p.X ^ 2))) + (((12 : K) * (p.L ^ 2)) * (p.P ^ 5))) + ((((-3 : K) * p.L) * p.X) * (p.P ^ 5))) = 0 ↔ (((((((-6 : K) * (p.L ^ 2)) * (p.P ^ 5)) + (((-4 : K) * (p.P ^ 5)) * (p.X ^ 2))) + (((-7/4 : K) * (p.param 0)) * (p.P ^ 6))) + (((5/2 : K) * (p.param 1)) * (p.P ^ 5))) + ((((3/2 : K) * p.L) * p.X) * (p.P ^ 5))) = 0 :=
    hs11 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn3))
  have hs13 : (((-2 : K) * (p.X ^ 2)) + (((-1 : K) * p.P) * (p.param 0))) = (-2 : K)^1 * (p.param 1) := by
    rw [sol4] <;> field_simp [hn3] <;> ring
  have hi14 : (((-2 : K) * (p.X ^ 2)) + (((-1 : K) * p.P) * (p.param 0))) = 0 ↔ (p.param 1) = 0 :=
    hs13 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn3))
  have hg15 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn16 : ((1/32 : K) * (p.P ^ 2)) ≠ 0 := by
    have h : ((1/32 : K) * p.P^2) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 2 hg15))
    convert h using 1 <;> ring
  have eq17 : (((((-3 : K) * (p.X ^ 2)) + ((4 : K) * (p.L ^ 2))) + (((-2 : K) * p.P) * (p.param 0))) + (((11 : K) * p.L) * p.X)) = 0 := by
    apply (mul_eq_zero.mp (_ : ((1/32 : K) * (p.P ^ 2)) * (((((-3 : K) * (p.X ^ 2)) + ((4 : K) * (p.L ^ 2))) + (((-2 : K) * p.P) * (p.param 0))) + (((11 : K) * p.L) * p.X)) = 0)).resolve_left hn16
    linear_combination (hi8.2 fF)
  have hg18 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn19 : ((-1 : K) * (p.P ^ 3)) ≠ 0 := by
    have h : ((-1 : K) * p.P^3) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 3 hg18))
    convert h using 1 <;> ring
  have eq20 : (((p.X ^ 2) + ((4 : K) * (p.L ^ 2))) + (((-2 : K) * p.L) * p.X)) = 0 := by
    apply (mul_eq_zero.mp (_ : ((-1 : K) * (p.P ^ 3)) * (((p.X ^ 2) + ((4 : K) * (p.L ^ 2))) + (((-2 : K) * p.L) * p.X)) = 0)).resolve_left hn19
    linear_combination (hi10.2 fW)
  have hg21 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn22 : (p.P ^ 5) ≠ 0 := by
    have h : ((1 : K) * p.P^5) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 5 hg21))
    convert h using 1 <;> ring
  have eq23 : (((((3 : K) * (p.X ^ 2)) + ((12 : K) * (p.L ^ 2))) + (p.P * (p.param 0))) + (((-3 : K) * p.L) * p.X)) = 0 := by
    apply (mul_eq_zero.mp (_ : (p.P ^ 5) * (((((3 : K) * (p.X ^ 2)) + ((12 : K) * (p.L ^ 2))) + (p.P * (p.param 0))) + (((-3 : K) * p.L) * p.X)) = 0)).resolve_left hn22
    linear_combination (hi12.2 fA)
  have hg24 : (((2 : K) * (p.X ^ 2)) + (p.P * (p.param 0))) ≠ 0 := by
    intro hz
    apply (hi14.not.mpr hh)
    calc (((-2 : K) * (p.X ^ 2)) + (((-1 : K) * p.P) * (p.param 0))) = (((2 : K) * (p.X ^ 2)) + (p.P * (p.param 0))) * (-1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn25 : (((-2 : K) * (p.X ^ 2)) + (((-1 : K) * p.P) * (p.param 0))) ≠ 0 := by
    have h : ((-1 : K) * (((2 : K) * (p.X ^ 2)) + (p.P * (p.param 0)))^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg24))
    convert h using 1 <;> ring
  have ht26 : (((-2 : K) * (p.X ^ 2)) + (((-1 : K) * p.P) * (p.param 0))) ^ 2 = 0 := by
    linear_combination (((((-8/21 : K) * (p.X ^ 2)) + (((-208/399 : K) * p.L) * p.X)) + (((-3/19 : K) * p.P) * (p.param 0)))) * eq17 + (((((-660/133 : K) * (p.X ^ 2)) + (((-36/19 : K) * p.P) * (p.param 0))) + (((208/57 : K) * p.L) * p.X))) * eq20 + (((((1040/399 : K) * (p.X ^ 2)) + (((-416/399 : K) * p.L) * p.X)) + (((13/19 : K) * p.P) * (p.param 0)))) * eq23
  exact False.elim (hn25 (pow_eq_zero ht26))

/-- slope strict. -/
private theorem leaf5 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : p.m = 0)
    (c1 : p.b = 0)
    (c2 : 0 ≤ p.q)
    (c3 : 0 < ((-1 : ℚ) + p.q))
    (c4 : 0 < ((-2 : ℚ) + p.q)) : RegularResult p := by
  have hc : InCell p.m p.b p.q regular5Basis := by
    intro v hv
    simp only [regular5Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : regular5M.value p.env = (p.m : K) := by
    change ((0 : ℚ) : K) = (p.m : K)
    exact_mod_cast (show (0 : ℚ) = p.m by linarith)
  have hbSub : regular5B.value p.env = (p.b : K) := by
    change ((0 : ℚ) : K) = (p.b : K)
    exact_mod_cast (show (0 : ℚ) = p.b by linarith)
  have hqSub : regular5Q.value p.env = (p.q : K) := by
    change (p.q : K) = (p.q : K)
    exact_mod_cast (show p.q = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub regular5S (by decide +kernel)
  change ((((1/2 : ℚ) : K) * p.P) * (p.param 0)) = 0 at fS
  push_cast at fS
  have hP0 : p.P ≠ 0 := hP (by linarith)
  have hg1 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg2 : (p.param 0) ≠ 0 := by
    intro hz
    apply hδ
    calc (p.param 0) = (p.param 0) * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn3 : (((1/2 : K) * p.P) * (p.param 0)) ≠ 0 := by
    have h : (((1/2 : K) * p.P^1) * (p.param 0)^1) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg1)) (pow_ne_zero 1 hg2))
    convert h using 1 <;> ring
  have eq4 : (1 : K) = 0 := by
    apply (mul_eq_zero.mp (_ : (((1/2 : K) * p.P) * (p.param 0)) * (1 : K) = 0)).resolve_left hn3
    linear_combination fS
  have hn5 : (1 : K) ≠ 0 := by
    have h : (1 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have ht6 : (1 : K) ^ 1 = 0 := by
    linear_combination ((1 : K)) * eq4
  exact False.elim (hn5 (pow_eq_zero ht6))

theorem classify (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : p.m = 0) (c1 : p.b = 0) (c2 : 0 ≤ p.q) : RegularResult p := by
  rcases lt_trichotomy ((-1 : ℚ) + p.q) 0 with try1 | try1 | try1
  · rcases lt_trichotomy p.q 0 with try2 | try2 | try2
    · exfalso; linarith
    · apply leaf0 p sys hδ hh hP <;> linarith
    · apply leaf1 p sys hδ hh hP <;> linarith
  · apply leaf2 p sys hδ hh hP <;> linarith
  · rcases lt_trichotomy ((-2 : ℚ) + p.q) 0 with try2 | try2 | try2
    · apply leaf3 p sys hδ hh hP <;> linarith
    · apply leaf4 p sys hδ hh hP <;> linarith
    · apply leaf5 p sys hδ hh hP <;> linarith

end QS.GermPole.CoverRegular
