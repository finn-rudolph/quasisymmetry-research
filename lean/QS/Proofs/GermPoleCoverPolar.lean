module

public import QS.Proofs.GermPoleResults
public import QS.Data.GermPoleCoverPolar
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Generated from cert_polar.json. Face identities, guarded substitutions and
cofactors are checked over the entire rational cell. -/
public section
namespace QS.GermPole.CoverPolar
open Data
variable {K : Type*} [Field K] [CharZero K]

set_option maxRecDepth 16384
-- Normalization of the larger polarized faces and their cofactors.
set_option maxHeartbeats 8000000

/-- small pole, below wall. -/
private theorem leaf0 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hX : p.X ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : 0 < p.m)
    (c1 : (p.b + ((-1 : ℚ) * p.m)) = 0)
    (c2 : 0 ≤ p.q)
    (c3 : 0 < (((2 : ℚ) + ((-1 : ℚ) * p.q)) + ((2 : ℚ) * p.m)))
    (c4 : 0 < ((1 : ℚ) + ((-1 : ℚ) * p.m)))
    (c5 : 0 < ((1 : ℚ) + ((-1 : ℚ) * p.q))) : PolarResult p := by
  have hc : InCell p.m p.b p.q polar0Basis := by
    intro v hv
    simp only [polar0Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : polar0M.value p.env = (p.m : K) := by
    change (p.m : K) = (p.m : K)
    exact_mod_cast (show p.m = p.m by linarith)
  have hbSub : polar0B.value p.env = (p.b : K) := by
    change (p.m : K) = (p.b : K)
    exact_mod_cast (show p.m = p.b by linarith)
  have hqSub : polar0Q.value p.env = (p.q : K) := by
    change (p.q : K) = (p.q : K)
    exact_mod_cast (show p.q = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub polar0S (by decide +kernel)
  change ((p.X ^ 2) + (((((1/2 : ℚ) : K) * p.L) * p.X) * (p.m : K))) = 0 at fS
  push_cast at fS
  have fB := FaceRecord.sound sys hc hmSub hbSub hqSub polar0B (by decide +kernel)
  change (((((((p.L ^ 3) + (((-2 : ℚ) : K) * (p.X ^ 3))) + ((((-5 : ℚ) : K) * p.X) * (p.L ^ 2))) + ((((-1/4 : ℚ) : K) * (p.m : K)) * (p.L ^ 3))) + ((((-1/4 : ℚ) : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + ((((15/2 : ℚ) : K) * p.L) * (p.X ^ 2))) + (((((1/4 : ℚ) : K) * p.X) * (p.m : K)) * (p.L ^ 2))) = 0 at fB
  push_cast at fB
  have hg1 : p.X ≠ 0 := by
    intro hz
    apply hX
    calc p.X = p.X * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn2 : ((1/2 : K) * p.X) ≠ 0 := by
    have h : ((1/2 : K) * p.X^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg1))
    convert h using 1 <;> ring
  have eq3 : (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 := by
    apply (mul_eq_zero.mp (_ : ((1/2 : K) * p.X) * (((2 : K) * p.X) + (p.L * (p.m : K))) = 0)).resolve_left hn2
    linear_combination fS
  have hn4 : (2 : K) ≠ 0 := by
    have h : (2 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol5 : p.X = (((-1 : K) * p.L) * (p.m : K)) / (2 : K) := by
    apply (eq_div_iff hn4).2
    linear_combination eq3
  have hs6 : (0 : K) = (2 : K)^1 * (((2 : K) * p.X) + (p.L * (p.m : K))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi7 : (0 : K) = 0 ↔ (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 :=
    hs6 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hs8 : (((((8 : K) * (p.L ^ 3)) + (((2 : K) * (p.L ^ 3)) * ((p.m : K) ^ 3))) + (((12 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((18 : K) * (p.m : K)) * (p.L ^ 3))) = (2 : K)^3 * (((((((p.L ^ 3) + ((-2 : K) * (p.X ^ 3))) + (((-5 : K) * p.X) * (p.L ^ 2))) + (((-1/4 : K) * (p.m : K)) * (p.L ^ 3))) + (((-1/4 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((15/2 : K) * p.L) * (p.X ^ 2))) + ((((1/4 : K) * p.X) * (p.m : K)) * (p.L ^ 2))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi9 : (((((8 : K) * (p.L ^ 3)) + (((2 : K) * (p.L ^ 3)) * ((p.m : K) ^ 3))) + (((12 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((18 : K) * (p.m : K)) * (p.L ^ 3))) = 0 ↔ (((((((p.L ^ 3) + ((-2 : K) * (p.X ^ 3))) + (((-5 : K) * p.X) * (p.L ^ 2))) + (((-1/4 : K) * (p.m : K)) * (p.L ^ 3))) + (((-1/4 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((15/2 : K) * p.L) * (p.X ^ 2))) + ((((1/4 : K) * p.X) * (p.m : K)) * (p.L ^ 2))) = 0 :=
    hs8 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 3 hn4))
  have hs10 : (((-1 : K) * p.L) * (p.m : K)) = (2 : K)^1 * p.X := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi11 : (((-1 : K) * p.L) * (p.m : K)) = 0 ↔ p.X = 0 :=
    hs10 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hg12 : ((4 : K) + (p.m : K)) ≠ 0 := by
    have hp : 0 < ((4 : ℚ) + p.m) := by
      linarith
    exact_mod_cast (show ((4 : ℚ) + p.m) ≠ 0 by linarith)
  have hg13 : ((1 : K) + (p.m : K)) ≠ 0 := by
    have hp : 0 < ((1 : ℚ) + p.m) := by
      linarith
    exact_mod_cast (show ((1 : ℚ) + p.m) ≠ 0 by linarith)
  have hg14 : p.L ≠ 0 := by
    intro hz
    apply (hi11.not.mpr hX)
    calc (((-1 : K) * p.L) * (p.m : K)) = p.L * ((-1 : K) * (p.m : K)) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn15 : (((((8 : K) * (p.L ^ 3)) + (((2 : K) * (p.L ^ 3)) * ((p.m : K) ^ 3))) + (((12 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((18 : K) * (p.m : K)) * (p.L ^ 3))) ≠ 0 := by
    have h : ((((2 : K) * ((4 : K) + (p.m : K))^1) * ((1 : K) + (p.m : K))^2) * p.L^3) ≠ 0 := (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg12)) (pow_ne_zero 2 hg13)) (pow_ne_zero 3 hg14))
    convert h using 1 <;> ring
  have eq16 : (1 : K) = 0 := by
    apply (mul_eq_zero.mp (_ : (((((8 : K) * (p.L ^ 3)) + (((2 : K) * (p.L ^ 3)) * ((p.m : K) ^ 3))) + (((12 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((18 : K) * (p.m : K)) * (p.L ^ 3))) * (1 : K) = 0)).resolve_left hn15
    linear_combination (hi9.2 fB)
  have hn17 : (1 : K) ≠ 0 := by
    have h : (1 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have ht18 : (1 : K) ^ 1 = 0 := by
    linear_combination ((1 : K)) * eq16
  exact False.elim (hn17 (pow_eq_zero ht18))

/-- small pole, wall. -/
private theorem leaf1 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hX : p.X ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : 0 < p.m)
    (c1 : (p.b + ((-1 : ℚ) * p.m)) = 0)
    (c2 : 0 ≤ p.q)
    (c3 : 0 < (((2 : ℚ) + ((-1 : ℚ) * p.q)) + ((2 : ℚ) * p.m)))
    (c4 : 0 < ((1 : ℚ) + ((-1 : ℚ) * p.m)))
    (c5 : ((-1 : ℚ) + p.q) = 0) : PolarResult p := by
  have hc : InCell p.m p.b p.q polar1Basis := by
    intro v hv
    simp only [polar1Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : polar1M.value p.env = (p.m : K) := by
    change (p.m : K) = (p.m : K)
    exact_mod_cast (show p.m = p.m by linarith)
  have hbSub : polar1B.value p.env = (p.b : K) := by
    change (p.m : K) = (p.b : K)
    exact_mod_cast (show p.m = p.b by linarith)
  have hqSub : polar1Q.value p.env = (p.q : K) := by
    change ((1 : ℚ) : K) = (p.q : K)
    exact_mod_cast (show (1 : ℚ) = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub polar1S (by decide +kernel)
  change ((p.X ^ 2) + (((((1/2 : ℚ) : K) * p.L) * p.X) * (p.m : K))) = 0 at fS
  push_cast at fS
  have fW := FaceRecord.sound sys hc hmSub hbSub hqSub polar1W (by decide +kernel)
  change ((((((((((6 : ℚ) : K) * p.P) * (p.X ^ 2)) + ((((3/2 : ℚ) : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((9/4 : ℚ) : K) * p.P) * (p.L ^ 2))) + (((((1/2 : ℚ) : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3))) + (((((-13/2 : ℚ) : K) * p.L) * p.P) * p.X)) + (((((-1/4 : ℚ) : K) * p.L) * p.X) * (p.P ^ 3))) + (((((1/4 : ℚ) : K) * p.P) * (p.m : K)) * (p.L ^ 2))) = 0 at fW
  push_cast at fW
  have fA := FaceRecord.sound sys hc hmSub hbSub hqSub polar1A (by decide +kernel)
  change (((((((((((((((-4 : ℚ) : K) * (p.P ^ 5)) * (p.X ^ 2)) + ((((-87/8 : ℚ) : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-61/8 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 3))) + ((((1/8 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 5))) + ((((89/2 : ℚ) : K) * p.P) * (p.X ^ 2))) + ((((267/16 : ℚ) : K) * p.P) * (p.L ^ 2))) + (((((1/2 : ℚ) : K) * p.L) * p.X) * (p.P ^ 5))) + (((((2 : ℚ) : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3))) + (((((-375/8 : ℚ) : K) * p.L) * p.P) * p.X)) + (((((-11/8 : ℚ) : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 5))) + (((((35/16 : ℚ) : K) * p.P) * (p.m : K)) * (p.L ^ 2))) + (((((313/16 : ℚ) : K) * p.L) * p.X) * (p.P ^ 3))) = 0 at fA
  push_cast at fA
  have fB := FaceRecord.sound sys hc hmSub hbSub hqSub polar1B (by decide +kernel)
  change ((((((((((((((((((((p.L ^ 3) + (((-2 : ℚ) : K) * (p.X ^ 3))) + ((((-77 : ℚ) : K) * (p.P ^ 2)) * (p.X ^ 3))) + ((((-5 : ℚ) : K) * p.X) * (p.L ^ 2))) + ((((11 : ℚ) : K) * (p.L ^ 3)) * (p.P ^ 2))) + ((((-97/8 : ℚ) : K) * (p.P ^ 4)) * (p.X ^ 3))) + ((((-1/4 : ℚ) : K) * (p.m : K)) * (p.L ^ 3))) + ((((-1/4 : ℚ) : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + ((((15/2 : ℚ) : K) * p.L) * (p.X ^ 2))) + (((p.L ^ 3) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + (((((-1 : ℚ) : K) * p.X) * (p.L ^ 2)) * (p.P ^ 4))) + (((((-48 : ℚ) : K) * p.X) * (p.L ^ 2)) * (p.P ^ 2))) + (((((2 : ℚ) : K) * (p.m : K)) * (p.L ^ 3)) * (p.P ^ 4))) + (((((1/4 : ℚ) : K) * p.X) * (p.m : K)) * (p.L ^ 2))) + (((((3/4 : ℚ) : K) * (p.L ^ 3)) * (p.P ^ 4)) * ((p.m : K) ^ 2))) + (((((15/2 : ℚ) : K) * p.L) * (p.P ^ 4)) * (p.X ^ 2))) + (((((29/4 : ℚ) : K) * (p.m : K)) * (p.L ^ 3)) * (p.P ^ 2))) + (((((375/4 : ℚ) : K) * p.L) * (p.P ^ 2)) * (p.X ^ 2))) + ((((((-87/8 : ℚ) : K) * p.X) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 2))) + ((((((-23/8 : ℚ) : K) * p.X) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 4))) = 0 at fB
  push_cast at fB
  have hP0 : p.P ≠ 0 := hP (by linarith)
  have hg1 : p.X ≠ 0 := by
    intro hz
    apply hX
    calc p.X = p.X * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn2 : ((1/2 : K) * p.X) ≠ 0 := by
    have h : ((1/2 : K) * p.X^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg1))
    convert h using 1 <;> ring
  have eq3 : (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 := by
    apply (mul_eq_zero.mp (_ : ((1/2 : K) * p.X) * (((2 : K) * p.X) + (p.L * (p.m : K))) = 0)).resolve_left hn2
    linear_combination fS
  have hn4 : (2 : K) ≠ 0 := by
    have h : (2 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol5 : p.X = (((-1 : K) * p.L) * (p.m : K)) / (2 : K) := by
    apply (eq_div_iff hn4).2
    linear_combination eq3
  have hs6 : (0 : K) = (2 : K)^1 * (((2 : K) * p.X) + (p.L * (p.m : K))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi7 : (0 : K) = 0 ↔ (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 :=
    hs6 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hs8 : (((((((9 : K) * p.P) * (p.L ^ 2)) + ((((6 : K) * p.P) * (p.L ^ 2)) * ((p.m : K) ^ 2))) + ((((14 : K) * p.P) * (p.m : K)) * (p.L ^ 2))) + ((((3/2 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + ((((5/2 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3))) = (2 : K)^2 * (((((((((6 : K) * p.P) * (p.X ^ 2)) + (((3/2 : K) * (p.P ^ 3)) * (p.X ^ 2))) + (((9/4 : K) * p.P) * (p.L ^ 2))) + ((((1/2 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((-13/2 : K) * p.L) * p.P) * p.X)) + ((((-1/4 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((1/4 : K) * p.P) * (p.m : K)) * (p.L ^ 2))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi9 : (((((((9 : K) * p.P) * (p.L ^ 2)) + ((((6 : K) * p.P) * (p.L ^ 2)) * ((p.m : K) ^ 2))) + ((((14 : K) * p.P) * (p.m : K)) * (p.L ^ 2))) + ((((3/2 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + ((((5/2 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3))) = 0 ↔ (((((((((6 : K) * p.P) * (p.X ^ 2)) + (((3/2 : K) * (p.P ^ 3)) * (p.X ^ 2))) + (((9/4 : K) * p.P) * (p.L ^ 2))) + ((((1/2 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((-13/2 : K) * p.L) * p.P) * p.X)) + ((((-1/4 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((1/4 : K) * p.P) * (p.m : K)) * (p.L ^ 2))) = 0 :=
    hs8 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 2 hn4))
  have hs10 : (((((((((((1/2 : K) * (p.L ^ 2)) * (p.P ^ 5)) + (((-61/2 : K) * (p.L ^ 2)) * (p.P ^ 3))) + (((267/4 : K) * p.P) * (p.L ^ 2))) + ((((-4 : K) * (p.L ^ 2)) * (p.P ^ 5)) * ((p.m : K) ^ 2))) + ((((-249/8 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((-87/8 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + ((((-13/2 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 5))) + ((((89/2 : K) * p.P) * (p.L ^ 2)) * ((p.m : K) ^ 2))) + ((((205/2 : K) * p.P) * (p.m : K)) * (p.L ^ 2))) = (2 : K)^2 * ((((((((((((((-4 : K) * (p.P ^ 5)) * (p.X ^ 2)) + (((-87/8 : K) * (p.P ^ 3)) * (p.X ^ 2))) + (((-61/8 : K) * (p.L ^ 2)) * (p.P ^ 3))) + (((1/8 : K) * (p.L ^ 2)) * (p.P ^ 5))) + (((89/2 : K) * p.P) * (p.X ^ 2))) + (((267/16 : K) * p.P) * (p.L ^ 2))) + ((((1/2 : K) * p.L) * p.X) * (p.P ^ 5))) + ((((2 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((-375/8 : K) * p.L) * p.P) * p.X)) + ((((-11/8 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 5))) + ((((35/16 : K) * p.P) * (p.m : K)) * (p.L ^ 2))) + ((((313/16 : K) * p.L) * p.X) * (p.P ^ 3))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi11 : (((((((((((1/2 : K) * (p.L ^ 2)) * (p.P ^ 5)) + (((-61/2 : K) * (p.L ^ 2)) * (p.P ^ 3))) + (((267/4 : K) * p.P) * (p.L ^ 2))) + ((((-4 : K) * (p.L ^ 2)) * (p.P ^ 5)) * ((p.m : K) ^ 2))) + ((((-249/8 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((-87/8 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + ((((-13/2 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 5))) + ((((89/2 : K) * p.P) * (p.L ^ 2)) * ((p.m : K) ^ 2))) + ((((205/2 : K) * p.P) * (p.m : K)) * (p.L ^ 2))) = 0 ↔ ((((((((((((((-4 : K) * (p.P ^ 5)) * (p.X ^ 2)) + (((-87/8 : K) * (p.P ^ 3)) * (p.X ^ 2))) + (((-61/8 : K) * (p.L ^ 2)) * (p.P ^ 3))) + (((1/8 : K) * (p.L ^ 2)) * (p.P ^ 5))) + (((89/2 : K) * p.P) * (p.X ^ 2))) + (((267/16 : K) * p.P) * (p.L ^ 2))) + ((((1/2 : K) * p.L) * p.X) * (p.P ^ 5))) + ((((2 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((-375/8 : K) * p.L) * p.P) * p.X)) + ((((-11/8 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 5))) + ((((35/16 : K) * p.P) * (p.m : K)) * (p.L ^ 2))) + ((((313/16 : K) * p.L) * p.X) * (p.P ^ 3))) = 0 :=
    hs10 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 2 hn4))
  have hs12 : ((((((((((((8 : K) * (p.L ^ 3)) + (((2 : K) * (p.L ^ 3)) * ((p.m : K) ^ 3))) + (((12 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((18 : K) * (p.m : K)) * (p.L ^ 3))) + (((88 : K) * (p.L ^ 3)) * (p.P ^ 2))) + ((((20 : K) * (p.m : K)) * (p.L ^ 3)) * (p.P ^ 4))) + ((((77 : K) * (p.L ^ 3)) * (p.P ^ 2)) * ((p.m : K) ^ 3))) + ((((239 : K) * (p.L ^ 3)) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + ((((250 : K) * (p.m : K)) * (p.L ^ 3)) * (p.P ^ 2))) + ((((65/2 : K) * (p.L ^ 3)) * (p.P ^ 4)) * ((p.m : K) ^ 2))) + ((((97/8 : K) * (p.L ^ 3)) * (p.P ^ 4)) * ((p.m : K) ^ 3))) = (2 : K)^3 * ((((((((((((((((((((p.L ^ 3) + ((-2 : K) * (p.X ^ 3))) + (((-77 : K) * (p.P ^ 2)) * (p.X ^ 3))) + (((-5 : K) * p.X) * (p.L ^ 2))) + (((11 : K) * (p.L ^ 3)) * (p.P ^ 2))) + (((-97/8 : K) * (p.P ^ 4)) * (p.X ^ 3))) + (((-1/4 : K) * (p.m : K)) * (p.L ^ 3))) + (((-1/4 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((15/2 : K) * p.L) * (p.X ^ 2))) + (((p.L ^ 3) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + ((((-1 : K) * p.X) * (p.L ^ 2)) * (p.P ^ 4))) + ((((-48 : K) * p.X) * (p.L ^ 2)) * (p.P ^ 2))) + ((((2 : K) * (p.m : K)) * (p.L ^ 3)) * (p.P ^ 4))) + ((((1/4 : K) * p.X) * (p.m : K)) * (p.L ^ 2))) + ((((3/4 : K) * (p.L ^ 3)) * (p.P ^ 4)) * ((p.m : K) ^ 2))) + ((((15/2 : K) * p.L) * (p.P ^ 4)) * (p.X ^ 2))) + ((((29/4 : K) * (p.m : K)) * (p.L ^ 3)) * (p.P ^ 2))) + ((((375/4 : K) * p.L) * (p.P ^ 2)) * (p.X ^ 2))) + (((((-87/8 : K) * p.X) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 2))) + (((((-23/8 : K) * p.X) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 4))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi13 : ((((((((((((8 : K) * (p.L ^ 3)) + (((2 : K) * (p.L ^ 3)) * ((p.m : K) ^ 3))) + (((12 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((18 : K) * (p.m : K)) * (p.L ^ 3))) + (((88 : K) * (p.L ^ 3)) * (p.P ^ 2))) + ((((20 : K) * (p.m : K)) * (p.L ^ 3)) * (p.P ^ 4))) + ((((77 : K) * (p.L ^ 3)) * (p.P ^ 2)) * ((p.m : K) ^ 3))) + ((((239 : K) * (p.L ^ 3)) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + ((((250 : K) * (p.m : K)) * (p.L ^ 3)) * (p.P ^ 2))) + ((((65/2 : K) * (p.L ^ 3)) * (p.P ^ 4)) * ((p.m : K) ^ 2))) + ((((97/8 : K) * (p.L ^ 3)) * (p.P ^ 4)) * ((p.m : K) ^ 3))) = 0 ↔ ((((((((((((((((((((p.L ^ 3) + ((-2 : K) * (p.X ^ 3))) + (((-77 : K) * (p.P ^ 2)) * (p.X ^ 3))) + (((-5 : K) * p.X) * (p.L ^ 2))) + (((11 : K) * (p.L ^ 3)) * (p.P ^ 2))) + (((-97/8 : K) * (p.P ^ 4)) * (p.X ^ 3))) + (((-1/4 : K) * (p.m : K)) * (p.L ^ 3))) + (((-1/4 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((15/2 : K) * p.L) * (p.X ^ 2))) + (((p.L ^ 3) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + ((((-1 : K) * p.X) * (p.L ^ 2)) * (p.P ^ 4))) + ((((-48 : K) * p.X) * (p.L ^ 2)) * (p.P ^ 2))) + ((((2 : K) * (p.m : K)) * (p.L ^ 3)) * (p.P ^ 4))) + ((((1/4 : K) * p.X) * (p.m : K)) * (p.L ^ 2))) + ((((3/4 : K) * (p.L ^ 3)) * (p.P ^ 4)) * ((p.m : K) ^ 2))) + ((((15/2 : K) * p.L) * (p.P ^ 4)) * (p.X ^ 2))) + ((((29/4 : K) * (p.m : K)) * (p.L ^ 3)) * (p.P ^ 2))) + ((((375/4 : K) * p.L) * (p.P ^ 2)) * (p.X ^ 2))) + (((((-87/8 : K) * p.X) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 2))) + (((((-23/8 : K) * p.X) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 4))) = 0 :=
    hs12 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 3 hn4))
  have hs14 : (((-1 : K) * p.L) * (p.m : K)) = (2 : K)^1 * p.X := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi15 : (((-1 : K) * p.L) * (p.m : K)) = 0 ↔ p.X = 0 :=
    hs14 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hg16 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg17 : p.L ≠ 0 := by
    intro hz
    apply (hi15.not.mpr hX)
    calc (((-1 : K) * p.L) * (p.m : K)) = p.L * ((-1 : K) * (p.m : K)) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn18 : (((1/2 : K) * p.P) * (p.L ^ 2)) ≠ 0 := by
    have h : (((1/2 : K) * p.P^1) * p.L^2) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg16)) (pow_ne_zero 2 hg17))
    convert h using 1 <;> ring
  have eq19 : (((((18 : K) + ((12 : K) * ((p.m : K) ^ 2))) + ((28 : K) * (p.m : K))) + (((3 : K) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + (((5 : K) * (p.m : K)) * (p.P ^ 2))) = 0 := by
    apply (mul_eq_zero.mp (_ : (((1/2 : K) * p.P) * (p.L ^ 2)) * (((((18 : K) + ((12 : K) * ((p.m : K) ^ 2))) + ((28 : K) * (p.m : K))) + (((3 : K) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + (((5 : K) * (p.m : K)) * (p.P ^ 2))) = 0)).resolve_left hn18
    linear_combination (hi9.2 fW)
  have hg20 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg21 : p.L ≠ 0 := by
    intro hz
    apply (hi15.not.mpr hX)
    calc (((-1 : K) * p.L) * (p.m : K)) = p.L * ((-1 : K) * (p.m : K)) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn22 : (((-1/8 : K) * p.P) * (p.L ^ 2)) ≠ 0 := by
    have h : (((-1/8 : K) * p.P^1) * p.L^2) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg20)) (pow_ne_zero 2 hg21))
    convert h using 1 <;> ring
  have eq23 : (((((((((-534 : K) + ((-820 : K) * (p.m : K))) + ((-356 : K) * ((p.m : K) ^ 2))) + ((-4 : K) * (p.P ^ 4))) + ((244 : K) * (p.P ^ 2))) + (((32 : K) * (p.P ^ 4)) * ((p.m : K) ^ 2))) + (((52 : K) * (p.m : K)) * (p.P ^ 4))) + (((87 : K) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + (((249 : K) * (p.m : K)) * (p.P ^ 2))) = 0 := by
    apply (mul_eq_zero.mp (_ : (((-1/8 : K) * p.P) * (p.L ^ 2)) * (((((((((-534 : K) + ((-820 : K) * (p.m : K))) + ((-356 : K) * ((p.m : K) ^ 2))) + ((-4 : K) * (p.P ^ 4))) + ((244 : K) * (p.P ^ 2))) + (((32 : K) * (p.P ^ 4)) * ((p.m : K) ^ 2))) + (((52 : K) * (p.m : K)) * (p.P ^ 4))) + (((87 : K) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + (((249 : K) * (p.m : K)) * (p.P ^ 2))) = 0)).resolve_left hn22
    linear_combination (hi11.2 fA)
  have hg24 : p.L ≠ 0 := by
    intro hz
    apply (hi15.not.mpr hX)
    calc (((-1 : K) * p.L) * (p.m : K)) = p.L * ((-1 : K) * (p.m : K)) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn25 : ((1/8 : K) * (p.L ^ 3)) ≠ 0 := by
    have h : ((1/8 : K) * p.L^3) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 3 hg24))
    convert h using 1 <;> ring
  have eq26 : (((((((((((64 : K) + ((16 : K) * ((p.m : K) ^ 3))) + ((96 : K) * ((p.m : K) ^ 2))) + ((144 : K) * (p.m : K))) + ((704 : K) * (p.P ^ 2))) + (((97 : K) * (p.P ^ 4)) * ((p.m : K) ^ 3))) + (((160 : K) * (p.m : K)) * (p.P ^ 4))) + (((260 : K) * (p.P ^ 4)) * ((p.m : K) ^ 2))) + (((616 : K) * (p.P ^ 2)) * ((p.m : K) ^ 3))) + (((1912 : K) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + (((2000 : K) * (p.m : K)) * (p.P ^ 2))) = 0 := by
    apply (mul_eq_zero.mp (_ : ((1/8 : K) * (p.L ^ 3)) * (((((((((((64 : K) + ((16 : K) * ((p.m : K) ^ 3))) + ((96 : K) * ((p.m : K) ^ 2))) + ((144 : K) * (p.m : K))) + ((704 : K) * (p.P ^ 2))) + (((97 : K) * (p.P ^ 4)) * ((p.m : K) ^ 3))) + (((160 : K) * (p.m : K)) * (p.P ^ 4))) + (((260 : K) * (p.P ^ 4)) * ((p.m : K) ^ 2))) + (((616 : K) * (p.P ^ 2)) * ((p.m : K) ^ 3))) + (((1912 : K) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + (((2000 : K) * (p.m : K)) * (p.P ^ 2))) = 0)).resolve_left hn25
    linear_combination (hi13.2 fB)
  have hg27 : ((1 : K) + ((2 : K) * (p.m : K))) ≠ 0 := by
    have hp : 0 < ((1 : ℚ) + ((2 : ℚ) * p.m)) := by
      linarith
    exact_mod_cast (show ((1 : ℚ) + ((2 : ℚ) * p.m)) ≠ 0 by linarith)
  have hg28 : ((3 : K) + ((2 : K) * (p.m : K))) ≠ 0 := by
    have hp : 0 < ((3 : ℚ) + ((2 : ℚ) * p.m)) := by
      linarith
    exact_mod_cast (show ((3 : ℚ) + ((2 : ℚ) * p.m)) ≠ 0 by linarith)
  have hn29 : (((3/4 : K) + ((p.m : K) ^ 2)) + ((2 : K) * (p.m : K))) ≠ 0 := by
    have h : (((1/4 : K) * ((1 : K) + ((2 : K) * (p.m : K)))^1) * ((3 : K) + ((2 : K) * (p.m : K)))^1) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg27)) (pow_ne_zero 1 hg28))
    convert h using 1 <;> ring
  have ht30 : (((3/4 : K) + ((p.m : K) ^ 2)) + ((2 : K) * (p.m : K))) ^ 1 = 0 := by
    linear_combination (((((((((((1537345/14831448 : K) + ((421377/617977 : K) * (p.P ^ 2))) + ((9202058/1853931 : K) * (p.m : K))) + ((62527003/14831448 : K) * ((p.m : K) ^ 4))) + ((428760463/29662896 : K) * ((p.m : K) ^ 3))) + ((1866469987/118651584 : K) * ((p.m : K) ^ 2))) + (((-18853847/14831448 : K) * (p.P ^ 2)) * ((p.m : K) ^ 3))) + (((-15606899/29662896 : K) * (p.P ^ 2)) * ((p.m : K) ^ 4))) + (((6507629/59325792 : K) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + (((17712989/9887632 : K) * (p.m : K)) * (p.P ^ 2)))) * eq19 + ((((((191535/1235954 : K) * (p.m : K)) + ((695849/4943816 : K) * ((p.m : K) ^ 4))) + ((4771263/9887632 : K) * ((p.m : K) ^ 3))) + ((61509073/118651584 : K) * ((p.m : K) ^ 2)))) * eq23 + (((((-344763/19775264 : K) + ((-4618027/59325792 : K) * (p.m : K))) + ((-2591507/29662896 : K) * ((p.m : K) ^ 2))) + ((-298221/9887632 : K) * ((p.m : K) ^ 3)))) * eq26
  exact False.elim (hn29 (pow_eq_zero ht30))

/-- small pole, large spin. -/
private theorem leaf2 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hX : p.X ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : 0 < p.m)
    (c1 : (p.b + ((-1 : ℚ) * p.m)) = 0)
    (c2 : 0 ≤ p.q)
    (c3 : 0 < (((2 : ℚ) + ((-1 : ℚ) * p.q)) + ((2 : ℚ) * p.m)))
    (c4 : 0 < ((1 : ℚ) + ((-1 : ℚ) * p.m)))
    (c5 : 0 < ((-1 : ℚ) + p.q)) : PolarResult p := by
  have hc : InCell p.m p.b p.q polar2Basis := by
    intro v hv
    simp only [polar2Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : polar2M.value p.env = (p.m : K) := by
    change (p.m : K) = (p.m : K)
    exact_mod_cast (show p.m = p.m by linarith)
  have hbSub : polar2B.value p.env = (p.b : K) := by
    change (p.m : K) = (p.b : K)
    exact_mod_cast (show p.m = p.b by linarith)
  have hqSub : polar2Q.value p.env = (p.q : K) := by
    change (p.q : K) = (p.q : K)
    exact_mod_cast (show p.q = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub polar2S (by decide +kernel)
  change ((p.X ^ 2) + (((((1/2 : ℚ) : K) * p.L) * p.X) * (p.m : K))) = 0 at fS
  push_cast at fS
  have fW := FaceRecord.sound sys hc hmSub hbSub hqSub polar2W (by decide +kernel)
  change (((((((((3/2 : ℚ) : K) * (p.P ^ 3)) * (p.X ^ 2)) + (((p.L ^ 2) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + (((((1/2 : ℚ) : K) * p.L) * p.X) * (p.P ^ 3))) + (((((-1 : ℚ) : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((((1/2 : ℚ) : K) * (p.m : K)) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((((-3/4 : ℚ) : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 3))) = 0 at fW
  push_cast at fW
  have hP0 : p.P ≠ 0 := hP (by linarith)
  have hg1 : p.X ≠ 0 := by
    intro hz
    apply hX
    calc p.X = p.X * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn2 : ((1/2 : K) * p.X) ≠ 0 := by
    have h : ((1/2 : K) * p.X^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg1))
    convert h using 1 <;> ring
  have eq3 : (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 := by
    apply (mul_eq_zero.mp (_ : ((1/2 : K) * p.X) * (((2 : K) * p.X) + (p.L * (p.m : K))) = 0)).resolve_left hn2
    linear_combination fS
  have hn4 : (2 : K) ≠ 0 := by
    have h : (2 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol5 : p.X = (((-1 : K) * p.L) * (p.m : K)) / (2 : K) := by
    apply (eq_div_iff hn4).2
    linear_combination eq3
  have hs6 : (0 : K) = (2 : K)^1 * (((2 : K) * p.X) + (p.L * (p.m : K))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi7 : (0 : K) = 0 ↔ (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 :=
    hs6 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hs8 : ((((((((-1 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3)) + ((((-4 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((4 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((3/2 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + (((((7/2 : K) * (p.m : K)) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) = (2 : K)^2 * ((((((((3/2 : K) * (p.P ^ 3)) * (p.X ^ 2)) + (((p.L ^ 2) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((1/2 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((-1 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + (((((1/2 : K) * (p.m : K)) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + (((((-3/4 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 3))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi9 : ((((((((-1 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3)) + ((((-4 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((4 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((3/2 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + (((((7/2 : K) * (p.m : K)) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) = 0 ↔ ((((((((3/2 : K) * (p.P ^ 3)) * (p.X ^ 2)) + (((p.L ^ 2) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((1/2 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((-1 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + (((((1/2 : K) * (p.m : K)) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + (((((-3/4 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 3))) = 0 :=
    hs8 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 2 hn4))
  have hs10 : (((-1 : K) * p.L) * (p.m : K)) = (2 : K)^1 * p.X := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi11 : (((-1 : K) * p.L) * (p.m : K)) = 0 ↔ p.X = 0 :=
    hs10 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hg12 : p.L ≠ 0 := by
    intro hz
    apply (hi11.not.mpr hX)
    calc (((-1 : K) * p.L) * (p.m : K)) = p.L * ((-1 : K) * (p.m : K)) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg13 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg14 : ((((((-8 : K) * (p.q : K)) + ((-2 : K) * (p.m : K))) + ((3 : K) * ((p.m : K) ^ 2))) + ((8 : K) * ((p.q : K) ^ 2))) + (((7 : K) * (p.m : K)) * (p.q : K))) ≠ 0 := by
    have hp : 0 < ((((((-8 : ℚ) * p.q) + ((-2 : ℚ) * p.m)) + ((3 : ℚ) * (p.m ^ 2))) + ((8 : ℚ) * (p.q ^ 2))) + (((7 : ℚ) * p.m) * p.q)) := by
      have hs15 : 0 < p.m := by linarith
      have hs16 : 0 < ((-1 : ℚ) + p.q) := by linarith
      calc 0 < (((((((3 : ℚ) * (p.m ^ 2)) * (1 : ℚ)) + (((5 : ℚ) * p.m) * (1 : ℚ))) + (((7 : ℚ) * p.m) * ((-1 : ℚ) + p.q))) + (((8 : ℚ) * (1 : ℚ)) * (((-1 : ℚ) + p.q) ^ 2))) + (((8 : ℚ) * (1 : ℚ)) * ((-1 : ℚ) + p.q))) := by positivity
           _ = _ := by ring
    exact_mod_cast (show ((((((-8 : ℚ) * p.q) + ((-2 : ℚ) * p.m)) + ((3 : ℚ) * (p.m ^ 2))) + ((8 : ℚ) * (p.q ^ 2))) + (((7 : ℚ) * p.m) * p.q)) ≠ 0 by linarith)
  have hn17 : ((((((((-1 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3)) + ((((-4 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((4 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((3/2 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + (((((7/2 : K) * (p.m : K)) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) ≠ 0 := by
    have h : ((((1/2 : K) * p.L^2) * p.P^3) * ((((((-8 : K) * (p.q : K)) + ((-2 : K) * (p.m : K))) + ((3 : K) * ((p.m : K) ^ 2))) + ((8 : K) * ((p.q : K) ^ 2))) + (((7 : K) * (p.m : K)) * (p.q : K)))^1) ≠ 0 := (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 2 hg12)) (pow_ne_zero 3 hg13)) (pow_ne_zero 1 hg14))
    convert h using 1 <;> ring
  have eq18 : (1 : K) = 0 := by
    apply (mul_eq_zero.mp (_ : ((((((((-1 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3)) + ((((-4 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((4 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((3/2 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + (((((7/2 : K) * (p.m : K)) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) * (1 : K) = 0)).resolve_left hn17
    linear_combination (hi9.2 fW)
  have hn19 : (1 : K) ≠ 0 := by
    have h : (1 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have ht20 : (1 : K) ^ 1 = 0 := by
    linear_combination ((1 : K)) * eq18
  exact False.elim (hn19 (pow_eq_zero ht20))

/-- unit pole, bounded spin. -/
private theorem leaf3 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hX : p.X ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : 0 < p.m)
    (c1 : (p.b + ((-1 : ℚ) * p.m)) = 0)
    (c2 : 0 ≤ p.q)
    (c3 : 0 < (((2 : ℚ) + ((-1 : ℚ) * p.q)) + ((2 : ℚ) * p.m)))
    (c4 : ((-1 : ℚ) + p.m) = 0)
    (c5 : 0 < ((1 : ℚ) + ((-1 : ℚ) * p.q)))
    (c6 : p.q = 0) : PolarResult p := by
  have hc : InCell p.m p.b p.q polar3Basis := by
    intro v hv
    simp only [polar3Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : polar3M.value p.env = (p.m : K) := by
    change ((1 : ℚ) : K) = (p.m : K)
    exact_mod_cast (show (1 : ℚ) = p.m by linarith)
  have hbSub : polar3B.value p.env = (p.b : K) := by
    change ((1 : ℚ) : K) = (p.b : K)
    exact_mod_cast (show (1 : ℚ) = p.b by linarith)
  have hqSub : polar3Q.value p.env = (p.q : K) := by
    change ((0 : ℚ) : K) = (p.q : K)
    exact_mod_cast (show (0 : ℚ) = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub polar3S (by decide +kernel)
  change ((p.X ^ 2) + ((((1/2 : ℚ) : K) * p.L) * p.X)) = 0 at fS
  push_cast at fS
  have fB := FaceRecord.sound sys hc hmSub hbSub hqSub polar3B (by decide +kernel)
  change ((((((((((((((((((((1/2 : ℚ) : K) * (p.L ^ 3)) + (((-2 : ℚ) : K) * (p.X ^ 3))) + (((280 : ℚ) : K) * (p.X ^ 5))) + (((5760 : ℚ) : K) * (p.X ^ 7))) + (((-43/4 : ℚ) : K) * (p.L ^ 7))) + (((-41/4 : ℚ) : K) * (p.L ^ 5))) + ((((-4544 : ℚ) : K) * p.L) * (p.X ^ 6))) + ((((-648 : ℚ) : K) * (p.L ^ 3)) * (p.X ^ 4))) + ((((-312 : ℚ) : K) * p.L) * (p.X ^ 4))) + ((((-160 : ℚ) : K) * (p.L ^ 5)) * (p.X ^ 2))) + ((((329 : ℚ) : K) * (p.L ^ 4)) * (p.X ^ 3))) + ((((1632 : ℚ) : K) * (p.L ^ 2)) * (p.X ^ 5))) + ((((-293/2 : ℚ) : K) * (p.L ^ 3)) * (p.X ^ 2))) + ((((-19/4 : ℚ) : K) * p.X) * (p.L ^ 2))) + ((((15/2 : ℚ) : K) * p.L) * (p.X ^ 2))) + ((((419/8 : ℚ) : K) * p.X) * (p.L ^ 4))) + ((((457/8 : ℚ) : K) * p.X) * (p.L ^ 6))) + ((((531/2 : ℚ) : K) * (p.L ^ 2)) * (p.X ^ 3))) = 0 at fB
  push_cast at fB
  have hg1 : p.X ≠ 0 := by
    intro hz
    apply hX
    calc p.X = p.X * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn2 : ((1/2 : K) * p.X) ≠ 0 := by
    have h : ((1/2 : K) * p.X^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg1))
    convert h using 1 <;> ring
  have eq3 : (p.L + ((2 : K) * p.X)) = 0 := by
    apply (mul_eq_zero.mp (_ : ((1/2 : K) * p.X) * (p.L + ((2 : K) * p.X)) = 0)).resolve_left hn2
    linear_combination fS
  have hn4 : (2 : K) ≠ 0 := by
    have h : (2 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol5 : p.X = ((-1 : K) * p.L) / (2 : K) := by
    apply (eq_div_iff hn4).2
    linear_combination eq3
  have hs6 : (0 : K) = (2 : K)^1 * (p.L + ((2 : K) * p.X)) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi7 : (0 : K) = 0 ↔ (p.L + ((2 : K) * p.X)) = 0 :=
    hs6 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hs8 : ((((-41976 : K) * (p.L ^ 7)) + ((-17216 : K) * (p.L ^ 5))) + ((640 : K) * (p.L ^ 3))) = (2 : K)^7 * (((((((((((((((((((1/2 : K) * (p.L ^ 3)) + ((-2 : K) * (p.X ^ 3))) + ((280 : K) * (p.X ^ 5))) + ((5760 : K) * (p.X ^ 7))) + ((-43/4 : K) * (p.L ^ 7))) + ((-41/4 : K) * (p.L ^ 5))) + (((-4544 : K) * p.L) * (p.X ^ 6))) + (((-648 : K) * (p.L ^ 3)) * (p.X ^ 4))) + (((-312 : K) * p.L) * (p.X ^ 4))) + (((-160 : K) * (p.L ^ 5)) * (p.X ^ 2))) + (((329 : K) * (p.L ^ 4)) * (p.X ^ 3))) + (((1632 : K) * (p.L ^ 2)) * (p.X ^ 5))) + (((-293/2 : K) * (p.L ^ 3)) * (p.X ^ 2))) + (((-19/4 : K) * p.X) * (p.L ^ 2))) + (((15/2 : K) * p.L) * (p.X ^ 2))) + (((419/8 : K) * p.X) * (p.L ^ 4))) + (((457/8 : K) * p.X) * (p.L ^ 6))) + (((531/2 : K) * (p.L ^ 2)) * (p.X ^ 3))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi9 : ((((-41976 : K) * (p.L ^ 7)) + ((-17216 : K) * (p.L ^ 5))) + ((640 : K) * (p.L ^ 3))) = 0 ↔ (((((((((((((((((((1/2 : K) * (p.L ^ 3)) + ((-2 : K) * (p.X ^ 3))) + ((280 : K) * (p.X ^ 5))) + ((5760 : K) * (p.X ^ 7))) + ((-43/4 : K) * (p.L ^ 7))) + ((-41/4 : K) * (p.L ^ 5))) + (((-4544 : K) * p.L) * (p.X ^ 6))) + (((-648 : K) * (p.L ^ 3)) * (p.X ^ 4))) + (((-312 : K) * p.L) * (p.X ^ 4))) + (((-160 : K) * (p.L ^ 5)) * (p.X ^ 2))) + (((329 : K) * (p.L ^ 4)) * (p.X ^ 3))) + (((1632 : K) * (p.L ^ 2)) * (p.X ^ 5))) + (((-293/2 : K) * (p.L ^ 3)) * (p.X ^ 2))) + (((-19/4 : K) * p.X) * (p.L ^ 2))) + (((15/2 : K) * p.L) * (p.X ^ 2))) + (((419/8 : K) * p.X) * (p.L ^ 4))) + (((457/8 : K) * p.X) * (p.L ^ 6))) + (((531/2 : K) * (p.L ^ 2)) * (p.X ^ 3))) = 0 :=
    hs8 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 7 hn4))
  have hs10 : ((-1 : K) * p.L) = (2 : K)^1 * p.X := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi11 : ((-1 : K) * p.L) = 0 ↔ p.X = 0 :=
    hs10 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hs12 : (((-80 : K) + ((2152 : K) * (p.L ^ 2))) + ((5247 : K) * (p.L ^ 4))) = (2 : K)^4 * (((-5 : K) + ((538 : K) * (p.X ^ 2))) + ((5247 : K) * (p.X ^ 4))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi13 : (((-80 : K) + ((2152 : K) * (p.L ^ 2))) + ((5247 : K) * (p.L ^ 4))) = 0 ↔ (((-5 : K) + ((538 : K) * (p.X ^ 2))) + ((5247 : K) * (p.X ^ 4))) = 0 :=
    hs12 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 4 hn4))
  have hg14 : p.L ≠ 0 := by
    intro hz
    apply (hi11.not.mpr hX)
    calc ((-1 : K) * p.L) = p.L * (-1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn15 : ((-8 : K) * (p.L ^ 3)) ≠ 0 := by
    have h : ((-8 : K) * p.L^3) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 3 hg14))
    convert h using 1 <;> ring
  have eq16 : (((-80 : K) + ((2152 : K) * (p.L ^ 2))) + ((5247 : K) * (p.L ^ 4))) = 0 := by
    apply (mul_eq_zero.mp (_ : ((-8 : K) * (p.L ^ 3)) * (((-80 : K) + ((2152 : K) * (p.L ^ 2))) + ((5247 : K) * (p.L ^ 4))) = 0)).resolve_left hn15
    linear_combination (hi9.2 fB)
  have ht17 : (0 : K) ^ 1 = 0 := by
    ring
  have ht18 : (((-80 : K) + ((2152 : K) * (p.L ^ 2))) + ((5247 : K) * (p.L ^ 4))) ^ 1 = 0 := by
    linear_combination ((1 : K)) * eq16
  have target19 : (p.L + ((2 : K) * p.X)) = 0 := by
    linear_combination (hi7.1 (pow_eq_zero ht17))
  have target20 : (((1 : K) + ((9 : K) * (p.X ^ 2))) * ((-5 : K) + ((583 : K) * (p.X ^ 2)))) = 0 := by
    linear_combination (hi13.1 (pow_eq_zero ht18))
  refine Or.inl ⟨by linarith, by linarith, (by linear_combination target19), (by linear_combination target20)⟩

/-- unit pole, subwall. -/
private theorem leaf4 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hX : p.X ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : 0 < p.m)
    (c1 : (p.b + ((-1 : ℚ) * p.m)) = 0)
    (c2 : 0 ≤ p.q)
    (c3 : 0 < (((2 : ℚ) + ((-1 : ℚ) * p.q)) + ((2 : ℚ) * p.m)))
    (c4 : ((-1 : ℚ) + p.m) = 0)
    (c5 : 0 < ((1 : ℚ) + ((-1 : ℚ) * p.q)))
    (c6 : 0 < p.q) : PolarResult p := by
  have hc : InCell p.m p.b p.q polar4Basis := by
    intro v hv
    simp only [polar4Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : polar4M.value p.env = (p.m : K) := by
    change ((1 : ℚ) : K) = (p.m : K)
    exact_mod_cast (show (1 : ℚ) = p.m by linarith)
  have hbSub : polar4B.value p.env = (p.b : K) := by
    change ((1 : ℚ) : K) = (p.b : K)
    exact_mod_cast (show (1 : ℚ) = p.b by linarith)
  have hqSub : polar4Q.value p.env = (p.q : K) := by
    change (p.q : K) = (p.q : K)
    exact_mod_cast (show p.q = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub polar4S (by decide +kernel)
  change ((p.X ^ 2) + ((((1/2 : ℚ) : K) * p.L) * p.X)) = 0 at fS
  push_cast at fS
  have fW := FaceRecord.sound sys hc hmSub hbSub hqSub polar4W (by decide +kernel)
  change (((((((((((((((((((((((6 : ℚ) : K) * p.P) * (p.X ^ 2)) + ((((56 : ℚ) : K) * p.P) * (p.X ^ 4))) + ((((5/2 : ℚ) : K) * p.P) * (p.L ^ 2))) + ((((5/2 : ℚ) : K) * p.P) * (p.L ^ 4))) + (((((-8 : ℚ) : K) * p.L) * p.P) * (p.X ^ 3))) + (((((-6 : ℚ) : K) * p.L) * p.P) * p.X)) + (((((-6 : ℚ) : K) * p.P) * p.X) * (p.L ^ 3))) + (((((9 : ℚ) : K) * p.P) * (p.L ^ 2)) * (p.X ^ 2))) + (((((-5/4 : ℚ) : K) * p.P) * (p.q : K)) * (p.L ^ 4))) + (((((-3/2 : ℚ) : K) * p.P) * (p.L ^ 4)) * ((p.q : K) ^ 2))) + (((((-1/4 : ℚ) : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + (((((-1/4 : ℚ) : K) * p.P) * (p.L ^ 4)) * ((p.q : K) ^ 3))) + (((((1/4 : ℚ) : K) * p.P) * (p.q : K)) * (p.L ^ 2))) + ((((((1/2 : ℚ) : K) * p.P) * p.X) * (p.L ^ 3)) * ((p.q : K) ^ 3))) + ((((((-17 : ℚ) : K) * p.P) * (p.q : K)) * (p.L ^ 2)) * (p.X ^ 2))) + ((((((7 : ℚ) : K) * p.P) * p.X) * (p.q : K)) * (p.L ^ 3))) + ((((((12 : ℚ) : K) * p.L) * p.P) * (p.q : K)) * (p.X ^ 3))) + ((((((-11/2 : ℚ) : K) * p.P) * (p.L ^ 2)) * (p.X ^ 2)) * ((p.q : K) ^ 2))) + ((((((-1/2 : ℚ) : K) * p.L) * p.P) * p.X) * (p.q : K))) + ((((((19/4 : ℚ) : K) * p.P) * p.X) * (p.L ^ 3)) * ((p.q : K) ^ 2))) = 0 at fW
  push_cast at fW
  have fB := FaceRecord.sound sys hc hmSub hbSub hqSub polar4B (by decide +kernel)
  change ((((((((((((((((((((1/2 : ℚ) : K) * (p.L ^ 3)) + (((-2 : ℚ) : K) * (p.X ^ 3))) + (((280 : ℚ) : K) * (p.X ^ 5))) + (((5760 : ℚ) : K) * (p.X ^ 7))) + (((-43/4 : ℚ) : K) * (p.L ^ 7))) + (((-41/4 : ℚ) : K) * (p.L ^ 5))) + ((((-4544 : ℚ) : K) * p.L) * (p.X ^ 6))) + ((((-648 : ℚ) : K) * (p.L ^ 3)) * (p.X ^ 4))) + ((((-312 : ℚ) : K) * p.L) * (p.X ^ 4))) + ((((-160 : ℚ) : K) * (p.L ^ 5)) * (p.X ^ 2))) + ((((329 : ℚ) : K) * (p.L ^ 4)) * (p.X ^ 3))) + ((((1632 : ℚ) : K) * (p.L ^ 2)) * (p.X ^ 5))) + ((((-293/2 : ℚ) : K) * (p.L ^ 3)) * (p.X ^ 2))) + ((((-19/4 : ℚ) : K) * p.X) * (p.L ^ 2))) + ((((15/2 : ℚ) : K) * p.L) * (p.X ^ 2))) + ((((419/8 : ℚ) : K) * p.X) * (p.L ^ 4))) + ((((457/8 : ℚ) : K) * p.X) * (p.L ^ 6))) + ((((531/2 : ℚ) : K) * (p.L ^ 2)) * (p.X ^ 3))) = 0 at fB
  push_cast at fB
  have hP0 : p.P ≠ 0 := hP (by linarith)
  have hg1 : p.X ≠ 0 := by
    intro hz
    apply hX
    calc p.X = p.X * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn2 : ((1/2 : K) * p.X) ≠ 0 := by
    have h : ((1/2 : K) * p.X^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg1))
    convert h using 1 <;> ring
  have eq3 : (p.L + ((2 : K) * p.X)) = 0 := by
    apply (mul_eq_zero.mp (_ : ((1/2 : K) * p.X) * (p.L + ((2 : K) * p.X)) = 0)).resolve_left hn2
    linear_combination fS
  have hn4 : (2 : K) ≠ 0 := by
    have h : (2 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol5 : p.X = ((-1 : K) * p.L) / (2 : K) := by
    apply (eq_div_iff hn4).2
    linear_combination eq3
  have hs6 : (0 : K) = (2 : K)^1 * (p.L + ((2 : K) * p.X)) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi7 : (0 : K) = 0 ↔ (p.L + ((2 : K) * p.X)) = 0 :=
    hs6 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hs8 : (((((((((112 : K) * p.P) * (p.L ^ 2)) + (((196 : K) * p.P) * (p.L ^ 4))) + ((((-168 : K) * p.P) * (p.q : K)) * (p.L ^ 4))) + ((((-84 : K) * p.P) * (p.L ^ 4)) * ((p.q : K) ^ 2))) + ((((-8 : K) * p.P) * (p.L ^ 4)) * ((p.q : K) ^ 3))) + ((((-4 : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + ((((8 : K) * p.P) * (p.q : K)) * (p.L ^ 2))) = (2 : K)^4 * ((((((((((((((((((((((6 : K) * p.P) * (p.X ^ 2)) + (((56 : K) * p.P) * (p.X ^ 4))) + (((5/2 : K) * p.P) * (p.L ^ 2))) + (((5/2 : K) * p.P) * (p.L ^ 4))) + ((((-8 : K) * p.L) * p.P) * (p.X ^ 3))) + ((((-6 : K) * p.L) * p.P) * p.X)) + ((((-6 : K) * p.P) * p.X) * (p.L ^ 3))) + ((((9 : K) * p.P) * (p.L ^ 2)) * (p.X ^ 2))) + ((((-5/4 : K) * p.P) * (p.q : K)) * (p.L ^ 4))) + ((((-3/2 : K) * p.P) * (p.L ^ 4)) * ((p.q : K) ^ 2))) + ((((-1/4 : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + ((((-1/4 : K) * p.P) * (p.L ^ 4)) * ((p.q : K) ^ 3))) + ((((1/4 : K) * p.P) * (p.q : K)) * (p.L ^ 2))) + (((((1/2 : K) * p.P) * p.X) * (p.L ^ 3)) * ((p.q : K) ^ 3))) + (((((-17 : K) * p.P) * (p.q : K)) * (p.L ^ 2)) * (p.X ^ 2))) + (((((7 : K) * p.P) * p.X) * (p.q : K)) * (p.L ^ 3))) + (((((12 : K) * p.L) * p.P) * (p.q : K)) * (p.X ^ 3))) + (((((-11/2 : K) * p.P) * (p.L ^ 2)) * (p.X ^ 2)) * ((p.q : K) ^ 2))) + (((((-1/2 : K) * p.L) * p.P) * p.X) * (p.q : K))) + (((((19/4 : K) * p.P) * p.X) * (p.L ^ 3)) * ((p.q : K) ^ 2))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi9 : (((((((((112 : K) * p.P) * (p.L ^ 2)) + (((196 : K) * p.P) * (p.L ^ 4))) + ((((-168 : K) * p.P) * (p.q : K)) * (p.L ^ 4))) + ((((-84 : K) * p.P) * (p.L ^ 4)) * ((p.q : K) ^ 2))) + ((((-8 : K) * p.P) * (p.L ^ 4)) * ((p.q : K) ^ 3))) + ((((-4 : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + ((((8 : K) * p.P) * (p.q : K)) * (p.L ^ 2))) = 0 ↔ ((((((((((((((((((((((6 : K) * p.P) * (p.X ^ 2)) + (((56 : K) * p.P) * (p.X ^ 4))) + (((5/2 : K) * p.P) * (p.L ^ 2))) + (((5/2 : K) * p.P) * (p.L ^ 4))) + ((((-8 : K) * p.L) * p.P) * (p.X ^ 3))) + ((((-6 : K) * p.L) * p.P) * p.X)) + ((((-6 : K) * p.P) * p.X) * (p.L ^ 3))) + ((((9 : K) * p.P) * (p.L ^ 2)) * (p.X ^ 2))) + ((((-5/4 : K) * p.P) * (p.q : K)) * (p.L ^ 4))) + ((((-3/2 : K) * p.P) * (p.L ^ 4)) * ((p.q : K) ^ 2))) + ((((-1/4 : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + ((((-1/4 : K) * p.P) * (p.L ^ 4)) * ((p.q : K) ^ 3))) + ((((1/4 : K) * p.P) * (p.q : K)) * (p.L ^ 2))) + (((((1/2 : K) * p.P) * p.X) * (p.L ^ 3)) * ((p.q : K) ^ 3))) + (((((-17 : K) * p.P) * (p.q : K)) * (p.L ^ 2)) * (p.X ^ 2))) + (((((7 : K) * p.P) * p.X) * (p.q : K)) * (p.L ^ 3))) + (((((12 : K) * p.L) * p.P) * (p.q : K)) * (p.X ^ 3))) + (((((-11/2 : K) * p.P) * (p.L ^ 2)) * (p.X ^ 2)) * ((p.q : K) ^ 2))) + (((((-1/2 : K) * p.L) * p.P) * p.X) * (p.q : K))) + (((((19/4 : K) * p.P) * p.X) * (p.L ^ 3)) * ((p.q : K) ^ 2))) = 0 :=
    hs8 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 4 hn4))
  have hs10 : ((((-41976 : K) * (p.L ^ 7)) + ((-17216 : K) * (p.L ^ 5))) + ((640 : K) * (p.L ^ 3))) = (2 : K)^7 * (((((((((((((((((((1/2 : K) * (p.L ^ 3)) + ((-2 : K) * (p.X ^ 3))) + ((280 : K) * (p.X ^ 5))) + ((5760 : K) * (p.X ^ 7))) + ((-43/4 : K) * (p.L ^ 7))) + ((-41/4 : K) * (p.L ^ 5))) + (((-4544 : K) * p.L) * (p.X ^ 6))) + (((-648 : K) * (p.L ^ 3)) * (p.X ^ 4))) + (((-312 : K) * p.L) * (p.X ^ 4))) + (((-160 : K) * (p.L ^ 5)) * (p.X ^ 2))) + (((329 : K) * (p.L ^ 4)) * (p.X ^ 3))) + (((1632 : K) * (p.L ^ 2)) * (p.X ^ 5))) + (((-293/2 : K) * (p.L ^ 3)) * (p.X ^ 2))) + (((-19/4 : K) * p.X) * (p.L ^ 2))) + (((15/2 : K) * p.L) * (p.X ^ 2))) + (((419/8 : K) * p.X) * (p.L ^ 4))) + (((457/8 : K) * p.X) * (p.L ^ 6))) + (((531/2 : K) * (p.L ^ 2)) * (p.X ^ 3))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi11 : ((((-41976 : K) * (p.L ^ 7)) + ((-17216 : K) * (p.L ^ 5))) + ((640 : K) * (p.L ^ 3))) = 0 ↔ (((((((((((((((((((1/2 : K) * (p.L ^ 3)) + ((-2 : K) * (p.X ^ 3))) + ((280 : K) * (p.X ^ 5))) + ((5760 : K) * (p.X ^ 7))) + ((-43/4 : K) * (p.L ^ 7))) + ((-41/4 : K) * (p.L ^ 5))) + (((-4544 : K) * p.L) * (p.X ^ 6))) + (((-648 : K) * (p.L ^ 3)) * (p.X ^ 4))) + (((-312 : K) * p.L) * (p.X ^ 4))) + (((-160 : K) * (p.L ^ 5)) * (p.X ^ 2))) + (((329 : K) * (p.L ^ 4)) * (p.X ^ 3))) + (((1632 : K) * (p.L ^ 2)) * (p.X ^ 5))) + (((-293/2 : K) * (p.L ^ 3)) * (p.X ^ 2))) + (((-19/4 : K) * p.X) * (p.L ^ 2))) + (((15/2 : K) * p.L) * (p.X ^ 2))) + (((419/8 : K) * p.X) * (p.L ^ 4))) + (((457/8 : K) * p.X) * (p.L ^ 6))) + (((531/2 : K) * (p.L ^ 2)) * (p.X ^ 3))) = 0 :=
    hs10 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 7 hn4))
  have hs12 : ((-1 : K) * p.L) = (2 : K)^1 * p.X := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi13 : ((-1 : K) * p.L) = 0 ↔ p.X = 0 :=
    hs12 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hg14 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg15 : p.L ≠ 0 := by
    intro hz
    apply (hi13.not.mpr hX)
    calc ((-1 : K) * p.L) = p.L * (-1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn16 : (((-4 : K) * p.P) * (p.L ^ 2)) ≠ 0 := by
    have h : (((-4 : K) * p.P^1) * p.L^2) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg14)) (pow_ne_zero 2 hg15))
    convert h using 1 <;> ring
  have eq17 : (((((((-28 : K) + ((p.q : K) ^ 2)) + ((-49 : K) * (p.L ^ 2))) + ((-2 : K) * (p.q : K))) + (((2 : K) * (p.L ^ 2)) * ((p.q : K) ^ 3))) + (((21 : K) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + (((42 : K) * (p.q : K)) * (p.L ^ 2))) = 0 := by
    apply (mul_eq_zero.mp (_ : (((-4 : K) * p.P) * (p.L ^ 2)) * (((((((-28 : K) + ((p.q : K) ^ 2)) + ((-49 : K) * (p.L ^ 2))) + ((-2 : K) * (p.q : K))) + (((2 : K) * (p.L ^ 2)) * ((p.q : K) ^ 3))) + (((21 : K) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + (((42 : K) * (p.q : K)) * (p.L ^ 2))) = 0)).resolve_left hn16
    linear_combination (hi9.2 fW)
  have hg18 : p.L ≠ 0 := by
    intro hz
    apply (hi13.not.mpr hX)
    calc ((-1 : K) * p.L) = p.L * (-1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn19 : ((-8 : K) * (p.L ^ 3)) ≠ 0 := by
    have h : ((-8 : K) * p.L^3) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 3 hg18))
    convert h using 1 <;> ring
  have eq20 : (((-80 : K) + ((2152 : K) * (p.L ^ 2))) + ((5247 : K) * (p.L ^ 4))) = 0 := by
    apply (mul_eq_zero.mp (_ : ((-8 : K) * (p.L ^ 3)) * (((-80 : K) + ((2152 : K) * (p.L ^ 2))) + ((5247 : K) * (p.L ^ 4))) = 0)).resolve_left hn19
    linear_combination (hi11.2 fB)
  have hg21 : ((-4 : K) + (p.q : K)) ≠ 0 := by
    have hp : 0 < ((4 : ℚ) + ((-1 : ℚ) * p.q)) := by
      linarith
    exact_mod_cast (show ((-4 : ℚ) + p.q) ≠ 0 by linarith)
  have hg22 : ((4 : K) + (p.q : K)) ≠ 0 := by
    have hp : 0 < ((4 : ℚ) + p.q) := by
      linarith
    exact_mod_cast (show ((4 : ℚ) + p.q) ≠ 0 by linarith)
  have hg23 : (((14 : K) + ((8 : K) * ((p.q : K) ^ 2))) + ((43 : K) * (p.q : K))) ≠ 0 := by
    have hp : 0 < (((14 : ℚ) + ((8 : ℚ) * (p.q ^ 2))) + ((43 : ℚ) * p.q)) := by
      have hs24 : 0 < p.q := by linarith
      calc 0 < (((14 : ℚ) + ((8 : ℚ) * (p.q ^ 2))) + ((43 : ℚ) * p.q)) := by positivity
           _ = _ := by ring
    exact_mod_cast (show (((14 : ℚ) + ((8 : ℚ) * (p.q ^ 2))) + ((43 : ℚ) * p.q)) ≠ 0 by linarith)
  have hg25 : (((4326 : K) + ((40 : K) * ((p.q : K) ^ 2))) + ((1163 : K) * (p.q : K))) ≠ 0 := by
    have hp : 0 < (((4326 : ℚ) + ((40 : ℚ) * (p.q ^ 2))) + ((1163 : ℚ) * p.q)) := by
      have hs26 : 0 < p.q := by linarith
      calc 0 < (((4326 : ℚ) + ((40 : ℚ) * (p.q ^ 2))) + ((1163 : ℚ) * p.q)) := by positivity
           _ = _ := by ring
    exact_mod_cast (show (((4326 : ℚ) + ((40 : ℚ) * (p.q ^ 2))) + ((1163 : ℚ) * p.q)) ≠ 0 by linarith)
  have hn27 : (((((((-15141/5 : K) + ((p.q : K) ^ 6)) + ((-10115 : K) * (p.q : K))) + ((-325567/80 : K) * ((p.q : K) ^ 2))) + ((689/20 : K) * ((p.q : K) ^ 5))) + ((6479/80 : K) * ((p.q : K) ^ 3))) + ((80057/320 : K) * ((p.q : K) ^ 4))) ≠ 0 := by
    have h : (((((1/320 : K) * ((-4 : K) + (p.q : K))^1) * ((4 : K) + (p.q : K))^1) * (((14 : K) + ((8 : K) * ((p.q : K) ^ 2))) + ((43 : K) * (p.q : K)))^1) * (((4326 : K) + ((40 : K) * ((p.q : K) ^ 2))) + ((1163 : K) * (p.q : K)))^1) ≠ 0 := (mul_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg21)) (pow_ne_zero 1 hg22)) (pow_ne_zero 1 hg23)) (pow_ne_zero 1 hg25))
    convert h using 1 <;> ring
  have ht28 : (((((((-15141/5 : K) + ((p.q : K) ^ 6)) + ((-10115 : K) * (p.q : K))) + ((-325567/80 : K) * ((p.q : K) ^ 2))) + ((689/20 : K) * ((p.q : K) ^ 5))) + ((6479/80 : K) * ((p.q : K) ^ 3))) + ((80057/320 : K) * ((p.q : K) ^ 4))) ^ 1 = 0 := by
    linear_combination (((((((((10367/80 : K) + ((-257103/320 : K) * (p.L ^ 2))) + ((269/20 : K) * ((p.q : K) ^ 3))) + ((7989/64 : K) * ((p.q : K) ^ 2))) + ((50439/160 : K) * (p.q : K))) + (((5247/160 : K) * (p.L ^ 2)) * ((p.q : K) ^ 3))) + (((110187/160 : K) * (p.q : K)) * (p.L ^ 2))) + (((110187/320 : K) * (p.L ^ 2)) * ((p.q : K) ^ 2)))) * eq17 + ((((((((-2401/320 : K) + ((-609/320 : K) * ((p.q : K) ^ 4))) + ((-49/10 : K) * ((p.q : K) ^ 3))) + ((-21/80 : K) * ((p.q : K) ^ 5))) + ((-1/80 : K) * ((p.q : K) ^ 6))) + ((147/160 : K) * ((p.q : K) ^ 2))) + ((1029/80 : K) * (p.q : K)))) * eq20
  exact False.elim (hn27 (pow_eq_zero ht28))

/-- unit pole, wall. -/
private theorem leaf5 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hX : p.X ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : 0 < p.m)
    (c1 : (p.b + ((-1 : ℚ) * p.m)) = 0)
    (c2 : 0 ≤ p.q)
    (c3 : 0 < (((2 : ℚ) + ((-1 : ℚ) * p.q)) + ((2 : ℚ) * p.m)))
    (c4 : ((-1 : ℚ) + p.m) = 0)
    (c5 : ((-1 : ℚ) + p.q) = 0) : PolarResult p := by
  have hc : InCell p.m p.b p.q polar5Basis := by
    intro v hv
    simp only [polar5Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : polar5M.value p.env = (p.m : K) := by
    change ((1 : ℚ) : K) = (p.m : K)
    exact_mod_cast (show (1 : ℚ) = p.m by linarith)
  have hbSub : polar5B.value p.env = (p.b : K) := by
    change ((1 : ℚ) : K) = (p.b : K)
    exact_mod_cast (show (1 : ℚ) = p.b by linarith)
  have hqSub : polar5Q.value p.env = (p.q : K) := by
    change ((1 : ℚ) : K) = (p.q : K)
    exact_mod_cast (show (1 : ℚ) = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub polar5S (by decide +kernel)
  change ((p.X ^ 2) + ((((1/2 : ℚ) : K) * p.L) * p.X)) = 0 at fS
  push_cast at fS
  have fW := FaceRecord.sound sys hc hmSub hbSub hqSub polar5W (by decide +kernel)
  change ((((((((((((((1/2 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 3)) + ((((6 : ℚ) : K) * p.P) * (p.X ^ 2))) + ((((56 : ℚ) : K) * p.P) * (p.X ^ 4))) + ((((-1/2 : ℚ) : K) * p.P) * (p.L ^ 4))) + ((((3/2 : ℚ) : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((5/2 : ℚ) : K) * p.P) * (p.L ^ 2))) + (((((4 : ℚ) : K) * p.L) * p.P) * (p.X ^ 3))) + (((((-27/2 : ℚ) : K) * p.P) * (p.L ^ 2)) * (p.X ^ 2))) + (((((-13/2 : ℚ) : K) * p.L) * p.P) * p.X)) + (((((-1/4 : ℚ) : K) * p.L) * p.X) * (p.P ^ 3))) + (((((25/4 : ℚ) : K) * p.P) * p.X) * (p.L ^ 3))) = 0 at fW
  push_cast at fW
  have fB := FaceRecord.sound sys hc hmSub hbSub hqSub polar5B (by decide +kernel)
  change ((((((((((((((((((((((((((((((((((1/2 : ℚ) : K) * (p.L ^ 3)) + (((-2 : ℚ) : K) * (p.X ^ 3))) + (((280 : ℚ) : K) * (p.X ^ 5))) + (((5760 : ℚ) : K) * (p.X ^ 7))) + (((-43/4 : ℚ) : K) * (p.L ^ 7))) + (((-41/4 : ℚ) : K) * (p.L ^ 5))) + ((((-4544 : ℚ) : K) * p.L) * (p.X ^ 6))) + ((((-1098 : ℚ) : K) * (p.P ^ 2)) * (p.X ^ 5))) + ((((-648 : ℚ) : K) * (p.L ^ 3)) * (p.X ^ 4))) + ((((-312 : ℚ) : K) * p.L) * (p.X ^ 4))) + ((((-160 : ℚ) : K) * (p.L ^ 5)) * (p.X ^ 2))) + ((((-77 : ℚ) : K) * (p.P ^ 2)) * (p.X ^ 3))) + ((((8 : ℚ) : K) * (p.L ^ 5)) * (p.P ^ 2))) + ((((329 : ℚ) : K) * (p.L ^ 4)) * (p.X ^ 3))) + ((((1632 : ℚ) : K) * (p.L ^ 2)) * (p.X ^ 5))) + ((((-293/2 : ℚ) : K) * (p.L ^ 3)) * (p.X ^ 2))) + ((((-97/8 : ℚ) : K) * (p.P ^ 4)) * (p.X ^ 3))) + ((((-19/4 : ℚ) : K) * p.X) * (p.L ^ 2))) + ((((11/4 : ℚ) : K) * (p.L ^ 3)) * (p.P ^ 4))) + ((((15/2 : ℚ) : K) * p.L) * (p.X ^ 2))) + ((((77/4 : ℚ) : K) * (p.L ^ 3)) * (p.P ^ 2))) + ((((419/8 : ℚ) : K) * p.X) * (p.L ^ 4))) + ((((457/8 : ℚ) : K) * p.X) * (p.L ^ 6))) + ((((531/2 : ℚ) : K) * (p.L ^ 2)) * (p.X ^ 3))) + (((((326 : ℚ) : K) * p.L) * (p.P ^ 2)) * (p.X ^ 4))) + (((((-471/8 : ℚ) : K) * p.X) * (p.L ^ 2)) * (p.P ^ 2))) + (((((-79/2 : ℚ) : K) * (p.L ^ 3)) * (p.P ^ 2)) * (p.X ^ 2))) + (((((-31/8 : ℚ) : K) * p.X) * (p.L ^ 2)) * (p.P ^ 4))) + (((((-15/8 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 2)) * (p.X ^ 3))) + (((((15/2 : ℚ) : K) * p.L) * (p.P ^ 4)) * (p.X ^ 2))) + (((((27/4 : ℚ) : K) * p.X) * (p.L ^ 4)) * (p.P ^ 2))) + (((((375/4 : ℚ) : K) * p.L) * (p.P ^ 2)) * (p.X ^ 2))) = 0 at fB
  push_cast at fB
  have hP0 : p.P ≠ 0 := hP (by linarith)
  have hg1 : p.X ≠ 0 := by
    intro hz
    apply hX
    calc p.X = p.X * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn2 : ((1/2 : K) * p.X) ≠ 0 := by
    have h : ((1/2 : K) * p.X^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg1))
    convert h using 1 <;> ring
  have eq3 : (p.L + ((2 : K) * p.X)) = 0 := by
    apply (mul_eq_zero.mp (_ : ((1/2 : K) * p.X) * (p.L + ((2 : K) * p.X)) = 0)).resolve_left hn2
    linear_combination fS
  have hn4 : (2 : K) ≠ 0 := by
    have h : (2 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol5 : p.X = ((-1 : K) * p.L) / (2 : K) := by
    apply (eq_div_iff hn4).2
    linear_combination eq3
  have hs6 : (0 : K) = (2 : K)^1 * (p.L + ((2 : K) * p.X)) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi7 : (0 : K) = 0 ↔ (p.L + ((2 : K) * p.X)) = 0 :=
    hs6 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hs8 : (((((-64 : K) * p.P) * (p.L ^ 4)) + (((16 : K) * (p.L ^ 2)) * (p.P ^ 3))) + (((116 : K) * p.P) * (p.L ^ 2))) = (2 : K)^4 * (((((((((((((1/2 : K) * (p.L ^ 2)) * (p.P ^ 3)) + (((6 : K) * p.P) * (p.X ^ 2))) + (((56 : K) * p.P) * (p.X ^ 4))) + (((-1/2 : K) * p.P) * (p.L ^ 4))) + (((3/2 : K) * (p.P ^ 3)) * (p.X ^ 2))) + (((5/2 : K) * p.P) * (p.L ^ 2))) + ((((4 : K) * p.L) * p.P) * (p.X ^ 3))) + ((((-27/2 : K) * p.P) * (p.L ^ 2)) * (p.X ^ 2))) + ((((-13/2 : K) * p.L) * p.P) * p.X)) + ((((-1/4 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((25/4 : K) * p.P) * p.X) * (p.L ^ 3))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi9 : (((((-64 : K) * p.P) * (p.L ^ 4)) + (((16 : K) * (p.L ^ 2)) * (p.P ^ 3))) + (((116 : K) * p.P) * (p.L ^ 2))) = 0 ↔ (((((((((((((1/2 : K) * (p.L ^ 2)) * (p.P ^ 3)) + (((6 : K) * p.P) * (p.X ^ 2))) + (((56 : K) * p.P) * (p.X ^ 4))) + (((-1/2 : K) * p.P) * (p.L ^ 4))) + (((3/2 : K) * (p.P ^ 3)) * (p.X ^ 2))) + (((5/2 : K) * p.P) * (p.L ^ 2))) + ((((4 : K) * p.L) * p.P) * (p.X ^ 3))) + ((((-27/2 : K) * p.P) * (p.L ^ 2)) * (p.X ^ 2))) + ((((-13/2 : K) * p.L) * p.P) * p.X)) + ((((-1/4 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((25/4 : K) * p.P) * p.X) * (p.L ^ 3))) = 0 :=
    hs8 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 4 hn4))
  have hs10 : (((((((-41976 : K) * (p.L ^ 7)) + ((-17216 : K) * (p.L ^ 5))) + ((640 : K) * (p.L ^ 3))) + (((1034 : K) * (p.L ^ 3)) * (p.P ^ 4))) + (((6358 : K) * (p.L ^ 5)) * (p.P ^ 2))) + (((10464 : K) * (p.L ^ 3)) * (p.P ^ 2))) = (2 : K)^7 * (((((((((((((((((((((((((((((((((1/2 : K) * (p.L ^ 3)) + ((-2 : K) * (p.X ^ 3))) + ((280 : K) * (p.X ^ 5))) + ((5760 : K) * (p.X ^ 7))) + ((-43/4 : K) * (p.L ^ 7))) + ((-41/4 : K) * (p.L ^ 5))) + (((-4544 : K) * p.L) * (p.X ^ 6))) + (((-1098 : K) * (p.P ^ 2)) * (p.X ^ 5))) + (((-648 : K) * (p.L ^ 3)) * (p.X ^ 4))) + (((-312 : K) * p.L) * (p.X ^ 4))) + (((-160 : K) * (p.L ^ 5)) * (p.X ^ 2))) + (((-77 : K) * (p.P ^ 2)) * (p.X ^ 3))) + (((8 : K) * (p.L ^ 5)) * (p.P ^ 2))) + (((329 : K) * (p.L ^ 4)) * (p.X ^ 3))) + (((1632 : K) * (p.L ^ 2)) * (p.X ^ 5))) + (((-293/2 : K) * (p.L ^ 3)) * (p.X ^ 2))) + (((-97/8 : K) * (p.P ^ 4)) * (p.X ^ 3))) + (((-19/4 : K) * p.X) * (p.L ^ 2))) + (((11/4 : K) * (p.L ^ 3)) * (p.P ^ 4))) + (((15/2 : K) * p.L) * (p.X ^ 2))) + (((77/4 : K) * (p.L ^ 3)) * (p.P ^ 2))) + (((419/8 : K) * p.X) * (p.L ^ 4))) + (((457/8 : K) * p.X) * (p.L ^ 6))) + (((531/2 : K) * (p.L ^ 2)) * (p.X ^ 3))) + ((((326 : K) * p.L) * (p.P ^ 2)) * (p.X ^ 4))) + ((((-471/8 : K) * p.X) * (p.L ^ 2)) * (p.P ^ 2))) + ((((-79/2 : K) * (p.L ^ 3)) * (p.P ^ 2)) * (p.X ^ 2))) + ((((-31/8 : K) * p.X) * (p.L ^ 2)) * (p.P ^ 4))) + ((((-15/8 : K) * (p.L ^ 2)) * (p.P ^ 2)) * (p.X ^ 3))) + ((((15/2 : K) * p.L) * (p.P ^ 4)) * (p.X ^ 2))) + ((((27/4 : K) * p.X) * (p.L ^ 4)) * (p.P ^ 2))) + ((((375/4 : K) * p.L) * (p.P ^ 2)) * (p.X ^ 2))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi11 : (((((((-41976 : K) * (p.L ^ 7)) + ((-17216 : K) * (p.L ^ 5))) + ((640 : K) * (p.L ^ 3))) + (((1034 : K) * (p.L ^ 3)) * (p.P ^ 4))) + (((6358 : K) * (p.L ^ 5)) * (p.P ^ 2))) + (((10464 : K) * (p.L ^ 3)) * (p.P ^ 2))) = 0 ↔ (((((((((((((((((((((((((((((((((1/2 : K) * (p.L ^ 3)) + ((-2 : K) * (p.X ^ 3))) + ((280 : K) * (p.X ^ 5))) + ((5760 : K) * (p.X ^ 7))) + ((-43/4 : K) * (p.L ^ 7))) + ((-41/4 : K) * (p.L ^ 5))) + (((-4544 : K) * p.L) * (p.X ^ 6))) + (((-1098 : K) * (p.P ^ 2)) * (p.X ^ 5))) + (((-648 : K) * (p.L ^ 3)) * (p.X ^ 4))) + (((-312 : K) * p.L) * (p.X ^ 4))) + (((-160 : K) * (p.L ^ 5)) * (p.X ^ 2))) + (((-77 : K) * (p.P ^ 2)) * (p.X ^ 3))) + (((8 : K) * (p.L ^ 5)) * (p.P ^ 2))) + (((329 : K) * (p.L ^ 4)) * (p.X ^ 3))) + (((1632 : K) * (p.L ^ 2)) * (p.X ^ 5))) + (((-293/2 : K) * (p.L ^ 3)) * (p.X ^ 2))) + (((-97/8 : K) * (p.P ^ 4)) * (p.X ^ 3))) + (((-19/4 : K) * p.X) * (p.L ^ 2))) + (((11/4 : K) * (p.L ^ 3)) * (p.P ^ 4))) + (((15/2 : K) * p.L) * (p.X ^ 2))) + (((77/4 : K) * (p.L ^ 3)) * (p.P ^ 2))) + (((419/8 : K) * p.X) * (p.L ^ 4))) + (((457/8 : K) * p.X) * (p.L ^ 6))) + (((531/2 : K) * (p.L ^ 2)) * (p.X ^ 3))) + ((((326 : K) * p.L) * (p.P ^ 2)) * (p.X ^ 4))) + ((((-471/8 : K) * p.X) * (p.L ^ 2)) * (p.P ^ 2))) + ((((-79/2 : K) * (p.L ^ 3)) * (p.P ^ 2)) * (p.X ^ 2))) + ((((-31/8 : K) * p.X) * (p.L ^ 2)) * (p.P ^ 4))) + ((((-15/8 : K) * (p.L ^ 2)) * (p.P ^ 2)) * (p.X ^ 3))) + ((((15/2 : K) * p.L) * (p.P ^ 4)) * (p.X ^ 2))) + ((((27/4 : K) * p.X) * (p.L ^ 4)) * (p.P ^ 2))) + ((((375/4 : K) * p.L) * (p.P ^ 2)) * (p.X ^ 2))) = 0 :=
    hs10 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 7 hn4))
  have hs12 : ((-1 : K) * p.L) = (2 : K)^1 * p.X := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi13 : ((-1 : K) * p.L) = 0 ↔ p.X = 0 :=
    hs12 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hs14 : ((14844 : K) + ((57904 : K) * (p.L ^ 2))) = (2 : K)^2 * ((3711 : K) + ((57904 : K) * (p.X ^ 2))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi15 : ((14844 : K) + ((57904 : K) * (p.L ^ 2))) = 0 ↔ ((3711 : K) + ((57904 : K) * (p.X ^ 2))) = 0 :=
    hs14 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 2 hn4))
  have hg16 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg17 : p.L ≠ 0 := by
    intro hz
    apply (hi13.not.mpr hX)
    calc ((-1 : K) * p.L) = p.L * (-1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn18 : (((-4 : K) * p.P) * (p.L ^ 2)) ≠ 0 := by
    have h : (((-4 : K) * p.P^1) * p.L^2) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg16)) (pow_ne_zero 2 hg17))
    convert h using 1 <;> ring
  have eq19 : (((-29 : K) + ((-4 : K) * (p.P ^ 2))) + ((16 : K) * (p.L ^ 2))) = 0 := by
    apply (mul_eq_zero.mp (_ : (((-4 : K) * p.P) * (p.L ^ 2)) * (((-29 : K) + ((-4 : K) * (p.P ^ 2))) + ((16 : K) * (p.L ^ 2))) = 0)).resolve_left hn18
    linear_combination (hi9.2 fW)
  have hg20 : p.L ≠ 0 := by
    intro hz
    apply (hi13.not.mpr hX)
    calc ((-1 : K) * p.L) = p.L * (-1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn21 : ((-2 : K) * (p.L ^ 3)) ≠ 0 := by
    have h : ((-2 : K) * p.L^3) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 3 hg20))
    convert h using 1 <;> ring
  have eq22 : ((((((-320 : K) + ((-5232 : K) * (p.P ^ 2))) + ((-517 : K) * (p.P ^ 4))) + ((8608 : K) * (p.L ^ 2))) + ((20988 : K) * (p.L ^ 4))) + (((-3179 : K) * (p.L ^ 2)) * (p.P ^ 2))) = 0 := by
    apply (mul_eq_zero.mp (_ : ((-2 : K) * (p.L ^ 3)) * ((((((-320 : K) + ((-5232 : K) * (p.P ^ 2))) + ((-517 : K) * (p.P ^ 4))) + ((8608 : K) * (p.L ^ 2))) + ((20988 : K) * (p.L ^ 4))) + (((-3179 : K) * (p.L ^ 2)) * (p.P ^ 2))) = 0)).resolve_left hn21
    linear_combination (hi11.2 fB)
  have ht23 : (0 : K) ^ 1 = 0 := by
    ring
  have ht24 : ((14844 : K) + ((57904 : K) * (p.L ^ 2))) ^ 1 = 0 := by
    linear_combination ((((-4748/9 : K) + ((-9328/5 : K) * (p.L ^ 2))) + ((-8272/45 : K) * (p.P ^ 2)))) * eq19 + ((64/45 : K)) * eq22
  have ht25 : ((119795 : K) + ((14476 : K) * (p.P ^ 2))) ^ 1 = 0 := by
    linear_combination ((((-37319/9 : K) + ((-9328/5 : K) * (p.L ^ 2))) + ((-8272/45 : K) * (p.P ^ 2)))) * eq19 + ((64/45 : K)) * eq22
  have target26 : (p.L + ((2 : K) * p.X)) = 0 := by
    linear_combination (hi7.1 (pow_eq_zero ht23))
  have target27 : ((3711 : K) + ((57904 : K) * (p.X ^ 2))) = 0 := by
    linear_combination (hi15.1 (pow_eq_zero ht24))
  have target28 : ((119795 : K) + ((14476 : K) * (p.P ^ 2))) = 0 := by
    linear_combination (pow_eq_zero ht25)
  refine Or.inr (Or.inl ⟨by linarith, by linarith, (by linear_combination target26), (by linear_combination target27), (by linear_combination target28)⟩)

/-- unit pole, large spin. -/
private theorem leaf6 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hX : p.X ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : 0 < p.m)
    (c1 : (p.b + ((-1 : ℚ) * p.m)) = 0)
    (c2 : 0 ≤ p.q)
    (c3 : 0 < (((2 : ℚ) + ((-1 : ℚ) * p.q)) + ((2 : ℚ) * p.m)))
    (c4 : ((-1 : ℚ) + p.m) = 0)
    (c5 : 0 < ((-1 : ℚ) + p.q)) : PolarResult p := by
  have hc : InCell p.m p.b p.q polar6Basis := by
    intro v hv
    simp only [polar6Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : polar6M.value p.env = (p.m : K) := by
    change ((1 : ℚ) : K) = (p.m : K)
    exact_mod_cast (show (1 : ℚ) = p.m by linarith)
  have hbSub : polar6B.value p.env = (p.b : K) := by
    change ((1 : ℚ) : K) = (p.b : K)
    exact_mod_cast (show (1 : ℚ) = p.b by linarith)
  have hqSub : polar6Q.value p.env = (p.q : K) := by
    change (p.q : K) = (p.q : K)
    exact_mod_cast (show p.q = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub polar6S (by decide +kernel)
  change ((p.X ^ 2) + ((((1/2 : ℚ) : K) * p.L) * p.X)) = 0 at fS
  push_cast at fS
  have fW := FaceRecord.sound sys hc hmSub hbSub hqSub polar6W (by decide +kernel)
  change ((((((((3/2 : ℚ) : K) * (p.P ^ 3)) * (p.X ^ 2)) + (((p.L ^ 2) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + (((((1/2 : ℚ) : K) * p.L) * p.X) * (p.P ^ 3))) + (((((-1/2 : ℚ) : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((((-3/4 : ℚ) : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 3))) = 0 at fW
  push_cast at fW
  have hP0 : p.P ≠ 0 := hP (by linarith)
  have hg1 : p.X ≠ 0 := by
    intro hz
    apply hX
    calc p.X = p.X * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn2 : ((1/2 : K) * p.X) ≠ 0 := by
    have h : ((1/2 : K) * p.X^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg1))
    convert h using 1 <;> ring
  have eq3 : (p.L + ((2 : K) * p.X)) = 0 := by
    apply (mul_eq_zero.mp (_ : ((1/2 : K) * p.X) * (p.L + ((2 : K) * p.X)) = 0)).resolve_left hn2
    linear_combination fS
  have hn4 : (2 : K) ≠ 0 := by
    have h : (2 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol5 : p.X = ((-1 : K) * p.L) / (2 : K) := by
    apply (eq_div_iff hn4).2
    linear_combination eq3
  have hs6 : (0 : K) = (2 : K)^1 * (p.L + ((2 : K) * p.X)) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi7 : (0 : K) = 0 ↔ (p.L + ((2 : K) * p.X)) = 0 :=
    hs6 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hs8 : (((((1/2 : K) * (p.L ^ 2)) * (p.P ^ 3)) + ((((4 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((-1/2 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) = (2 : K)^2 * (((((((3/2 : K) * (p.P ^ 3)) * (p.X ^ 2)) + (((p.L ^ 2) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((1/2 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((-1/2 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + (((((-3/4 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 3))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi9 : (((((1/2 : K) * (p.L ^ 2)) * (p.P ^ 3)) + ((((4 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((-1/2 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) = 0 ↔ (((((((3/2 : K) * (p.P ^ 3)) * (p.X ^ 2)) + (((p.L ^ 2) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((1/2 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((-1/2 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + (((((-3/4 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 3))) = 0 :=
    hs8 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 2 hn4))
  have hs10 : ((-1 : K) * p.L) = (2 : K)^1 * p.X := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi11 : ((-1 : K) * p.L) = 0 ↔ p.X = 0 :=
    hs10 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hg12 : p.L ≠ 0 := by
    intro hz
    apply (hi11.not.mpr hX)
    calc ((-1 : K) * p.L) = p.L * (-1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg13 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg14 : (((1 : K) + ((-1 : K) * (p.q : K))) + ((8 : K) * ((p.q : K) ^ 2))) ≠ 0 := by
    have hp : 0 < (((1 : ℚ) + ((-1 : ℚ) * p.q)) + ((8 : ℚ) * (p.q ^ 2))) := by
      have hs15 : 0 < ((-1 : ℚ) + p.q) := by linarith
      calc 0 < (((8 : ℚ) + ((8 : ℚ) * (((-1 : ℚ) + p.q) ^ 2))) + ((15 : ℚ) * ((-1 : ℚ) + p.q))) := by positivity
           _ = _ := by ring
    exact_mod_cast (show (((1 : ℚ) + ((-1 : ℚ) * p.q)) + ((8 : ℚ) * (p.q ^ 2))) ≠ 0 by linarith)
  have hn16 : (((((1/2 : K) * (p.L ^ 2)) * (p.P ^ 3)) + ((((4 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((-1/2 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) ≠ 0 := by
    have h : ((((1/2 : K) * p.L^2) * p.P^3) * (((1 : K) + ((-1 : K) * (p.q : K))) + ((8 : K) * ((p.q : K) ^ 2)))^1) ≠ 0 := (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 2 hg12)) (pow_ne_zero 3 hg13)) (pow_ne_zero 1 hg14))
    convert h using 1 <;> ring
  have eq17 : (1 : K) = 0 := by
    apply (mul_eq_zero.mp (_ : (((((1/2 : K) * (p.L ^ 2)) * (p.P ^ 3)) + ((((4 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((-1/2 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) * (1 : K) = 0)).resolve_left hn16
    linear_combination (hi9.2 fW)
  have hn18 : (1 : K) ≠ 0 := by
    have h : (1 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have ht19 : (1 : K) ^ 1 = 0 := by
    linear_combination ((1 : K)) * eq17
  exact False.elim (hn18 (pow_eq_zero ht19))

/-- large pole, lower spin. -/
private theorem leaf7 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hX : p.X ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : 0 < p.m)
    (c1 : (p.b + ((-1 : ℚ) * p.m)) = 0)
    (c2 : 0 ≤ p.q)
    (c3 : 0 < (((2 : ℚ) + ((-1 : ℚ) * p.q)) + ((2 : ℚ) * p.m)))
    (c4 : 0 < ((-1 : ℚ) + p.m))
    (c5 : 0 < (p.m + ((-1 : ℚ) * p.q))) : PolarResult p := by
  have hc : InCell p.m p.b p.q polar7Basis := by
    intro v hv
    simp only [polar7Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : polar7M.value p.env = (p.m : K) := by
    change (p.m : K) = (p.m : K)
    exact_mod_cast (show p.m = p.m by linarith)
  have hbSub : polar7B.value p.env = (p.b : K) := by
    change (p.m : K) = (p.b : K)
    exact_mod_cast (show p.m = p.b by linarith)
  have hqSub : polar7Q.value p.env = (p.q : K) := by
    change (p.q : K) = (p.q : K)
    exact_mod_cast (show p.q = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub polar7S (by decide +kernel)
  change ((p.X ^ 2) + (((((1/2 : ℚ) : K) * p.L) * p.X) * (p.m : K))) = 0 at fS
  push_cast at fS
  have fF := FaceRecord.sound sys hc hmSub hbSub hqSub polar7F (by decide +kernel)
  change (((((((((((1/2 : ℚ) : K) * p.L) * (p.X ^ 3)) + ((((-7/32 : ℚ) : K) * (p.L ^ 2)) * (p.X ^ 2))) + ((((-1/32 : ℚ) : K) * (p.m : K)) * (p.L ^ 4))) + ((((1/64 : ℚ) : K) * p.X) * (p.L ^ 3))) + ((((3/64 : ℚ) : K) * (p.L ^ 4)) * ((p.m : K) ^ 2))) + (((((-1/16 : ℚ) : K) * p.X) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((((-1/32 : ℚ) : K) * (p.m : K)) * (p.L ^ 2)) * (p.X ^ 2))) + (((((9/64 : ℚ) : K) * p.X) * (p.m : K)) * (p.L ^ 3))) = 0 at fF
  push_cast at fF
  have hg1 : p.X ≠ 0 := by
    intro hz
    apply hX
    calc p.X = p.X * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn2 : ((1/2 : K) * p.X) ≠ 0 := by
    have h : ((1/2 : K) * p.X^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg1))
    convert h using 1 <;> ring
  have eq3 : (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 := by
    apply (mul_eq_zero.mp (_ : ((1/2 : K) * p.X) * (((2 : K) * p.X) + (p.L * (p.m : K))) = 0)).resolve_left hn2
    linear_combination fS
  have hn4 : (2 : K) ≠ 0 := by
    have h : (2 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol5 : p.X = (((-1 : K) * p.L) * (p.m : K)) / (2 : K) := by
    apply (eq_div_iff hn4).2
    linear_combination eq3
  have hs6 : (0 : K) = (2 : K)^1 * (((2 : K) * p.X) + (p.L * (p.m : K))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi7 : (0 : K) = 0 ↔ (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 :=
    hs6 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hs8 : (((((-5/8 : K) * (p.L ^ 4)) * ((p.m : K) ^ 2)) + (((-5/16 : K) * (p.m : K)) * (p.L ^ 4))) + (((-5/16 : K) * (p.L ^ 4)) * ((p.m : K) ^ 3))) = (2 : K)^3 * ((((((((((1/2 : K) * p.L) * (p.X ^ 3)) + (((-7/32 : K) * (p.L ^ 2)) * (p.X ^ 2))) + (((-1/32 : K) * (p.m : K)) * (p.L ^ 4))) + (((1/64 : K) * p.X) * (p.L ^ 3))) + (((3/64 : K) * (p.L ^ 4)) * ((p.m : K) ^ 2))) + ((((-1/16 : K) * p.X) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + ((((-1/32 : K) * (p.m : K)) * (p.L ^ 2)) * (p.X ^ 2))) + ((((9/64 : K) * p.X) * (p.m : K)) * (p.L ^ 3))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi9 : (((((-5/8 : K) * (p.L ^ 4)) * ((p.m : K) ^ 2)) + (((-5/16 : K) * (p.m : K)) * (p.L ^ 4))) + (((-5/16 : K) * (p.L ^ 4)) * ((p.m : K) ^ 3))) = 0 ↔ ((((((((((1/2 : K) * p.L) * (p.X ^ 3)) + (((-7/32 : K) * (p.L ^ 2)) * (p.X ^ 2))) + (((-1/32 : K) * (p.m : K)) * (p.L ^ 4))) + (((1/64 : K) * p.X) * (p.L ^ 3))) + (((3/64 : K) * (p.L ^ 4)) * ((p.m : K) ^ 2))) + ((((-1/16 : K) * p.X) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + ((((-1/32 : K) * (p.m : K)) * (p.L ^ 2)) * (p.X ^ 2))) + ((((9/64 : K) * p.X) * (p.m : K)) * (p.L ^ 3))) = 0 :=
    hs8 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 3 hn4))
  have hs10 : (((-1 : K) * p.L) * (p.m : K)) = (2 : K)^1 * p.X := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi11 : (((-1 : K) * p.L) * (p.m : K)) = 0 ↔ p.X = 0 :=
    hs10 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hg12 : (p.m : K) ≠ 0 := by
    intro hz
    apply (hi11.not.mpr hX)
    calc (((-1 : K) * p.L) * (p.m : K)) = (p.m : K) * ((-1 : K) * p.L) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg13 : ((1 : K) + (p.m : K)) ≠ 0 := by
    have hp : 0 < ((1 : ℚ) + p.m) := by
      linarith
    exact_mod_cast (show ((1 : ℚ) + p.m) ≠ 0 by linarith)
  have hg14 : p.L ≠ 0 := by
    intro hz
    apply (hi11.not.mpr hX)
    calc (((-1 : K) * p.L) * (p.m : K)) = p.L * ((-1 : K) * (p.m : K)) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn15 : (((((-5/8 : K) * (p.L ^ 4)) * ((p.m : K) ^ 2)) + (((-5/16 : K) * (p.m : K)) * (p.L ^ 4))) + (((-5/16 : K) * (p.L ^ 4)) * ((p.m : K) ^ 3))) ≠ 0 := by
    have h : ((((-5/16 : K) * (p.m : K)^1) * ((1 : K) + (p.m : K))^2) * p.L^4) ≠ 0 := (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg12)) (pow_ne_zero 2 hg13)) (pow_ne_zero 4 hg14))
    convert h using 1 <;> ring
  have eq16 : (1 : K) = 0 := by
    apply (mul_eq_zero.mp (_ : (((((-5/8 : K) * (p.L ^ 4)) * ((p.m : K) ^ 2)) + (((-5/16 : K) * (p.m : K)) * (p.L ^ 4))) + (((-5/16 : K) * (p.L ^ 4)) * ((p.m : K) ^ 3))) * (1 : K) = 0)).resolve_left hn15
    linear_combination (hi9.2 fF)
  have hn17 : (1 : K) ≠ 0 := by
    have h : (1 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have ht18 : (1 : K) ^ 1 = 0 := by
    linear_combination ((1 : K)) * eq16
  exact False.elim (hn17 (pow_eq_zero ht18))

/-- quadrupole cancellation. -/
private theorem leaf8 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hX : p.X ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : 0 < p.m)
    (c1 : (p.b + ((-1 : ℚ) * p.m)) = 0)
    (c2 : 0 ≤ p.q)
    (c3 : 0 < (((2 : ℚ) + ((-1 : ℚ) * p.q)) + ((2 : ℚ) * p.m)))
    (c4 : 0 < ((-1 : ℚ) + p.m))
    (c5 : (p.q + ((-1 : ℚ) * p.m)) = 0) : PolarResult p := by
  have hc : InCell p.m p.b p.q polar8Basis := by
    intro v hv
    simp only [polar8Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : polar8M.value p.env = (p.m : K) := by
    change (p.m : K) = (p.m : K)
    exact_mod_cast (show p.m = p.m by linarith)
  have hbSub : polar8B.value p.env = (p.b : K) := by
    change (p.m : K) = (p.b : K)
    exact_mod_cast (show p.m = p.b by linarith)
  have hqSub : polar8Q.value p.env = (p.q : K) := by
    change (p.m : K) = (p.q : K)
    exact_mod_cast (show p.m = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub polar8S (by decide +kernel)
  change ((p.X ^ 2) + (((((1/2 : ℚ) : K) * p.L) * p.X) * (p.m : K))) = 0 at fS
  push_cast at fS
  have fF := FaceRecord.sound sys hc hmSub hbSub hqSub polar8F (by decide +kernel)
  change ((((((((((((((((1/2 : ℚ) : K) * p.L) * (p.X ^ 3)) + ((((-7/32 : ℚ) : K) * (p.L ^ 2)) * (p.X ^ 2))) + ((((-1/32 : ℚ) : K) * (p.m : K)) * (p.L ^ 4))) + ((((1/32 : ℚ) : K) * (p.P ^ 2)) * (p.X ^ 2))) + ((((1/64 : ℚ) : K) * p.X) * (p.L ^ 3))) + ((((3/64 : ℚ) : K) * (p.L ^ 4)) * ((p.m : K) ^ 2))) + (((((-3/64 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + (((((-1/16 : ℚ) : K) * p.X) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((((-1/32 : ℚ) : K) * (p.m : K)) * (p.L ^ 2)) * (p.X ^ 2))) + (((((-1/64 : ℚ) : K) * p.L) * p.X) * (p.P ^ 2))) + (((((1/32 : ℚ) : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 2))) + (((((9/64 : ℚ) : K) * p.X) * (p.m : K)) * (p.L ^ 3))) + ((((((-5/64 : ℚ) : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 2))) = 0 at fF
  push_cast at fF
  have hP0 : p.P ≠ 0 := hP (by linarith)
  have hg1 : p.X ≠ 0 := by
    intro hz
    apply hX
    calc p.X = p.X * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn2 : ((1/2 : K) * p.X) ≠ 0 := by
    have h : ((1/2 : K) * p.X^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg1))
    convert h using 1 <;> ring
  have eq3 : (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 := by
    apply (mul_eq_zero.mp (_ : ((1/2 : K) * p.X) * (((2 : K) * p.X) + (p.L * (p.m : K))) = 0)).resolve_left hn2
    linear_combination fS
  have hn4 : (2 : K) ≠ 0 := by
    have h : (2 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol5 : p.X = (((-1 : K) * p.L) * (p.m : K)) / (2 : K) := by
    apply (eq_div_iff hn4).2
    linear_combination eq3
  have hs6 : (0 : K) = (2 : K)^1 * (((2 : K) * p.X) + (p.L * (p.m : K))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi7 : (0 : K) = 0 ↔ (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 :=
    hs6 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hs8 : ((((((-5/8 : K) * (p.L ^ 4)) * ((p.m : K) ^ 2)) + (((-5/16 : K) * (p.m : K)) * (p.L ^ 4))) + (((-5/16 : K) * (p.L ^ 4)) * ((p.m : K) ^ 3))) + ((((5/16 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 2))) = (2 : K)^3 * (((((((((((((((1/2 : K) * p.L) * (p.X ^ 3)) + (((-7/32 : K) * (p.L ^ 2)) * (p.X ^ 2))) + (((-1/32 : K) * (p.m : K)) * (p.L ^ 4))) + (((1/32 : K) * (p.P ^ 2)) * (p.X ^ 2))) + (((1/64 : K) * p.X) * (p.L ^ 3))) + (((3/64 : K) * (p.L ^ 4)) * ((p.m : K) ^ 2))) + ((((-3/64 : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + ((((-1/16 : K) * p.X) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + ((((-1/32 : K) * (p.m : K)) * (p.L ^ 2)) * (p.X ^ 2))) + ((((-1/64 : K) * p.L) * p.X) * (p.P ^ 2))) + ((((1/32 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 2))) + ((((9/64 : K) * p.X) * (p.m : K)) * (p.L ^ 3))) + (((((-5/64 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 2))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi9 : ((((((-5/8 : K) * (p.L ^ 4)) * ((p.m : K) ^ 2)) + (((-5/16 : K) * (p.m : K)) * (p.L ^ 4))) + (((-5/16 : K) * (p.L ^ 4)) * ((p.m : K) ^ 3))) + ((((5/16 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 2))) = 0 ↔ (((((((((((((((1/2 : K) * p.L) * (p.X ^ 3)) + (((-7/32 : K) * (p.L ^ 2)) * (p.X ^ 2))) + (((-1/32 : K) * (p.m : K)) * (p.L ^ 4))) + (((1/32 : K) * (p.P ^ 2)) * (p.X ^ 2))) + (((1/64 : K) * p.X) * (p.L ^ 3))) + (((3/64 : K) * (p.L ^ 4)) * ((p.m : K) ^ 2))) + ((((-3/64 : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + ((((-1/16 : K) * p.X) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + ((((-1/32 : K) * (p.m : K)) * (p.L ^ 2)) * (p.X ^ 2))) + ((((-1/64 : K) * p.L) * p.X) * (p.P ^ 2))) + ((((1/32 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 2))) + ((((9/64 : K) * p.X) * (p.m : K)) * (p.L ^ 3))) + (((((-5/64 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 2))) = 0 :=
    hs8 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 3 hn4))
  have hs10 : (((-1 : K) * p.L) * (p.m : K)) = (2 : K)^1 * p.X := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi11 : (((-1 : K) * p.L) * (p.m : K)) = 0 ↔ p.X = 0 :=
    hs10 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hs12 : (((((-4 : K) * (p.L ^ 2)) + ((4 : K) * (p.P ^ 2))) + (((-8 : K) * (p.m : K)) * (p.L ^ 2))) + (((-4 : K) * (p.L ^ 2)) * ((p.m : K) ^ 2))) = (2 : K)^2 * ((((p.P ^ 2) + ((-1 : K) * (p.L ^ 2))) + ((-4 : K) * (p.X ^ 2))) + (((4 : K) * p.L) * p.X)) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi13 : (((((-4 : K) * (p.L ^ 2)) + ((4 : K) * (p.P ^ 2))) + (((-8 : K) * (p.m : K)) * (p.L ^ 2))) + (((-4 : K) * (p.L ^ 2)) * ((p.m : K) ^ 2))) = 0 ↔ ((((p.P ^ 2) + ((-1 : K) * (p.L ^ 2))) + ((-4 : K) * (p.X ^ 2))) + (((4 : K) * p.L) * p.X)) = 0 :=
    hs12 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 2 hn4))
  have hg14 : (p.m : K) ≠ 0 := by
    intro hz
    apply (hi11.not.mpr hX)
    calc (((-1 : K) * p.L) * (p.m : K)) = (p.m : K) * ((-1 : K) * p.L) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg15 : p.L ≠ 0 := by
    intro hz
    apply (hi11.not.mpr hX)
    calc (((-1 : K) * p.L) * (p.m : K)) = p.L * ((-1 : K) * (p.m : K)) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn16 : (((-5/16 : K) * (p.m : K)) * (p.L ^ 2)) ≠ 0 := by
    have h : (((-5/16 : K) * (p.m : K)^1) * p.L^2) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg14)) (pow_ne_zero 2 hg15))
    convert h using 1 <;> ring
  have eq17 : ((((p.L ^ 2) + ((-1 : K) * (p.P ^ 2))) + ((p.L ^ 2) * ((p.m : K) ^ 2))) + (((2 : K) * (p.m : K)) * (p.L ^ 2))) = 0 := by
    apply (mul_eq_zero.mp (_ : (((-5/16 : K) * (p.m : K)) * (p.L ^ 2)) * ((((p.L ^ 2) + ((-1 : K) * (p.P ^ 2))) + ((p.L ^ 2) * ((p.m : K) ^ 2))) + (((2 : K) * (p.m : K)) * (p.L ^ 2))) = 0)).resolve_left hn16
    linear_combination (hi9.2 fF)
  have ht18 : (0 : K) ^ 1 = 0 := by
    ring
  have ht19 : (((((-4 : K) * (p.L ^ 2)) + ((4 : K) * (p.P ^ 2))) + (((-8 : K) * (p.m : K)) * (p.L ^ 2))) + (((-4 : K) * (p.L ^ 2)) * ((p.m : K) ^ 2))) ^ 1 = 0 := by
    linear_combination ((-4 : K)) * eq17
  have target20 : (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 := by
    linear_combination (hi7.1 (pow_eq_zero ht18))
  have target21 : ((p.P ^ 2) + ((-1 : K) * ((((-1 : K) * p.L) + ((2 : K) * p.X)) ^ 2))) = 0 := by
    linear_combination (hi13.1 (pow_eq_zero ht19))
  refine Or.inr (Or.inr ⟨by linarith, by linarith, (by linear_combination target20), (by linear_combination target21)⟩)

/-- large pole, higher spin. -/
private theorem leaf9 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hX : p.X ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : 0 < p.m)
    (c1 : (p.b + ((-1 : ℚ) * p.m)) = 0)
    (c2 : 0 ≤ p.q)
    (c3 : 0 < (((2 : ℚ) + ((-1 : ℚ) * p.q)) + ((2 : ℚ) * p.m)))
    (c4 : 0 < ((-1 : ℚ) + p.m))
    (c5 : 0 < (p.q + ((-1 : ℚ) * p.m))) : PolarResult p := by
  have hc : InCell p.m p.b p.q polar9Basis := by
    intro v hv
    simp only [polar9Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : polar9M.value p.env = (p.m : K) := by
    change (p.m : K) = (p.m : K)
    exact_mod_cast (show p.m = p.m by linarith)
  have hbSub : polar9B.value p.env = (p.b : K) := by
    change (p.m : K) = (p.b : K)
    exact_mod_cast (show p.m = p.b by linarith)
  have hqSub : polar9Q.value p.env = (p.q : K) := by
    change (p.q : K) = (p.q : K)
    exact_mod_cast (show p.q = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub polar9S (by decide +kernel)
  change ((p.X ^ 2) + (((((1/2 : ℚ) : K) * p.L) * p.X) * (p.m : K))) = 0 at fS
  push_cast at fS
  have fW := FaceRecord.sound sys hc hmSub hbSub hqSub polar9W (by decide +kernel)
  change (((((((((3/2 : ℚ) : K) * (p.P ^ 3)) * (p.X ^ 2)) + (((p.L ^ 2) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + (((((1/2 : ℚ) : K) * p.L) * p.X) * (p.P ^ 3))) + (((((-1 : ℚ) : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((((1/2 : ℚ) : K) * (p.m : K)) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((((-3/4 : ℚ) : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 3))) = 0 at fW
  push_cast at fW
  have hP0 : p.P ≠ 0 := hP (by linarith)
  have hg1 : p.X ≠ 0 := by
    intro hz
    apply hX
    calc p.X = p.X * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn2 : ((1/2 : K) * p.X) ≠ 0 := by
    have h : ((1/2 : K) * p.X^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg1))
    convert h using 1 <;> ring
  have eq3 : (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 := by
    apply (mul_eq_zero.mp (_ : ((1/2 : K) * p.X) * (((2 : K) * p.X) + (p.L * (p.m : K))) = 0)).resolve_left hn2
    linear_combination fS
  have hn4 : (2 : K) ≠ 0 := by
    have h : (2 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol5 : p.X = (((-1 : K) * p.L) * (p.m : K)) / (2 : K) := by
    apply (eq_div_iff hn4).2
    linear_combination eq3
  have hs6 : (0 : K) = (2 : K)^1 * (((2 : K) * p.X) + (p.L * (p.m : K))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi7 : (0 : K) = 0 ↔ (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 :=
    hs6 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hs8 : ((((((((-1 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3)) + ((((-4 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((4 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((3/2 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + (((((7/2 : K) * (p.m : K)) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) = (2 : K)^2 * ((((((((3/2 : K) * (p.P ^ 3)) * (p.X ^ 2)) + (((p.L ^ 2) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((1/2 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((-1 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + (((((1/2 : K) * (p.m : K)) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + (((((-3/4 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 3))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi9 : ((((((((-1 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3)) + ((((-4 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((4 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((3/2 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + (((((7/2 : K) * (p.m : K)) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) = 0 ↔ ((((((((3/2 : K) * (p.P ^ 3)) * (p.X ^ 2)) + (((p.L ^ 2) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((1/2 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((-1 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + (((((1/2 : K) * (p.m : K)) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + (((((-3/4 : K) * p.L) * p.X) * (p.q : K)) * (p.P ^ 3))) = 0 :=
    hs8 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 2 hn4))
  have hs10 : (((-1 : K) * p.L) * (p.m : K)) = (2 : K)^1 * p.X := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi11 : (((-1 : K) * p.L) * (p.m : K)) = 0 ↔ p.X = 0 :=
    hs10 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hg12 : p.L ≠ 0 := by
    intro hz
    apply (hi11.not.mpr hX)
    calc (((-1 : K) * p.L) * (p.m : K)) = p.L * ((-1 : K) * (p.m : K)) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg13 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg14 : ((((((-8 : K) * (p.q : K)) + ((-2 : K) * (p.m : K))) + ((3 : K) * ((p.m : K) ^ 2))) + ((8 : K) * ((p.q : K) ^ 2))) + (((7 : K) * (p.m : K)) * (p.q : K))) ≠ 0 := by
    have hp : 0 < ((((((-8 : ℚ) * p.q) + ((-2 : ℚ) * p.m)) + ((3 : ℚ) * (p.m ^ 2))) + ((8 : ℚ) * (p.q ^ 2))) + (((7 : ℚ) * p.m) * p.q)) := by
      have hs15 : 0 < p.m := by linarith
      have hs16 : 0 < ((-1 : ℚ) + p.q) := by linarith
      calc 0 < (((((((3 : ℚ) * (p.m ^ 2)) * (1 : ℚ)) + (((5 : ℚ) * p.m) * (1 : ℚ))) + (((7 : ℚ) * p.m) * ((-1 : ℚ) + p.q))) + (((8 : ℚ) * (1 : ℚ)) * (((-1 : ℚ) + p.q) ^ 2))) + (((8 : ℚ) * (1 : ℚ)) * ((-1 : ℚ) + p.q))) := by positivity
           _ = _ := by ring
    exact_mod_cast (show ((((((-8 : ℚ) * p.q) + ((-2 : ℚ) * p.m)) + ((3 : ℚ) * (p.m ^ 2))) + ((8 : ℚ) * (p.q ^ 2))) + (((7 : ℚ) * p.m) * p.q)) ≠ 0 by linarith)
  have hn17 : ((((((((-1 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3)) + ((((-4 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((4 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((3/2 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + (((((7/2 : K) * (p.m : K)) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) ≠ 0 := by
    have h : ((((1/2 : K) * p.L^2) * p.P^3) * ((((((-8 : K) * (p.q : K)) + ((-2 : K) * (p.m : K))) + ((3 : K) * ((p.m : K) ^ 2))) + ((8 : K) * ((p.q : K) ^ 2))) + (((7 : K) * (p.m : K)) * (p.q : K)))^1) ≠ 0 := (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 2 hg12)) (pow_ne_zero 3 hg13)) (pow_ne_zero 1 hg14))
    convert h using 1 <;> ring
  have eq18 : (1 : K) = 0 := by
    apply (mul_eq_zero.mp (_ : ((((((((-1 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3)) + ((((-4 : K) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((4 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.q : K) ^ 2))) + ((((3/2 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + (((((7/2 : K) * (p.m : K)) * (p.q : K)) * (p.L ^ 2)) * (p.P ^ 3))) * (1 : K) = 0)).resolve_left hn17
    linear_combination (hi9.2 fW)
  have hn19 : (1 : K) ≠ 0 := by
    have h : (1 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have ht20 : (1 : K) ^ 1 = 0 := by
    linear_combination ((1 : K)) * eq18
  exact False.elim (hn19 (pow_eq_zero ht20))

/-- polar slope tie. -/
private theorem leaf10 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hX : p.X ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : 0 < p.m)
    (c1 : (p.b + ((-1 : ℚ) * p.m)) = 0)
    (c2 : 0 ≤ p.q)
    (c3 : (((-2 : ℚ) + p.q) + ((-2 : ℚ) * p.m)) = 0) : PolarResult p := by
  have hc : InCell p.m p.b p.q polar10Basis := by
    intro v hv
    simp only [polar10Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : polar10M.value p.env = (p.m : K) := by
    change (p.m : K) = (p.m : K)
    exact_mod_cast (show p.m = p.m by linarith)
  have hbSub : polar10B.value p.env = (p.b : K) := by
    change (p.m : K) = (p.b : K)
    exact_mod_cast (show p.m = p.b by linarith)
  have hqSub : polar10Q.value p.env = (p.q : K) := by
    change (((2 : ℚ) : K) + (((2 : ℚ) : K) * (p.m : K))) = (p.q : K)
    exact_mod_cast (show ((2 : ℚ) + ((2 : ℚ) * p.m)) = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub polar10S (by decide +kernel)
  change (((p.X ^ 2) + ((((1/2 : ℚ) : K) * p.P) * (p.param 0))) + (((((1/2 : ℚ) : K) * p.L) * p.X) * (p.m : K))) = 0 at fS
  push_cast at fS
  have fF := FaceRecord.sound sys hc hmSub hbSub hqSub polar10F (by decide +kernel)
  change ((((((((((-1/16 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 2)) + ((((1/32 : ℚ) : K) * (p.P ^ 2)) * (p.X ^ 2))) + ((((3/128 : ℚ) : K) * (p.param 0)) * (p.P ^ 3))) + (((((-11/64 : ℚ) : K) * p.L) * p.X) * (p.P ^ 2))) + (((((-7/32 : ℚ) : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 2))) + (((((-5/32 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + ((((((-5/32 : ℚ) : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 2))) = 0 at fF
  push_cast at fF
  have fW := FaceRecord.sound sys hc hmSub hbSub hqSub polar10W (by decide +kernel)
  change ((((((((((1/2 : ℚ) : K) * (p.param 0)) * (p.P ^ 4)) + ((((2 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 3))) + ((((3/2 : ℚ) : K) * (p.P ^ 3)) * (p.X ^ 2))) + (((((-1 : ℚ) : K) * p.L) * p.X) * (p.P ^ 3))) + (((((5 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + (((((7 : ℚ) : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((((-3/2 : ℚ) : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 3))) = 0 at fW
  push_cast at fW
  have fA := FaceRecord.sound sys hc hmSub hbSub hqSub polar10A (by decide +kernel)
  change ((((((((((-6 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 5)) + ((((-4 : ℚ) : K) * (p.P ^ 5)) * (p.X ^ 2))) + ((((-7/4 : ℚ) : K) * (p.param 0)) * (p.P ^ 6))) + (((((-71/4 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 5)) * ((p.m : K) ^ 2))) + (((((-45/2 : ℚ) : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 5))) + (((((3/2 : ℚ) : K) * p.L) * p.X) * (p.P ^ 5))) + ((((((2 : ℚ) : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 5))) = 0 at fA
  push_cast at fA
  have hP0 : p.P ≠ 0 := hP (by linarith)
  have hn1 : (1/2 : K) ≠ 0 := by
    have h : (1/2 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have eq2 : ((((2 : K) * (p.X ^ 2)) + (p.P * (p.param 0))) + ((p.L * p.X) * (p.m : K))) = 0 := by
    apply (mul_eq_zero.mp (_ : (1/2 : K) * ((((2 : K) * (p.X ^ 2)) + (p.P * (p.param 0))) + ((p.L * p.X) * (p.m : K))) = 0)).resolve_left hn1
    linear_combination fS
  have hg3 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn4 : p.P ≠ 0 := by
    have h : ((1 : K) * p.P^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg3))
    convert h using 1 <;> ring
  have sol5 : (p.param 0) = (((-2 : K) * (p.X ^ 2)) + ((((-1 : K) * p.L) * p.X) * (p.m : K))) / p.P := by
    apply (eq_div_iff hn4).2
    linear_combination eq2
  have hs6 : (0 : K) = p.P^1 * ((((2 : K) * (p.X ^ 2)) + (p.P * (p.param 0))) + ((p.L * p.X) * (p.m : K))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi7 : (0 : K) = 0 ↔ ((((2 : K) * (p.X ^ 2)) + (p.P * (p.param 0))) + ((p.L * p.X) * (p.m : K))) = 0 :=
    hs6 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hs8 : ((((((((-1/16 : K) * (p.L ^ 2)) * (p.P ^ 3)) + (((-1/64 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-11/64 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((-7/32 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((-5/32 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + (((((-23/128 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 3))) = p.P^1 * (((((((((-1/16 : K) * (p.L ^ 2)) * (p.P ^ 2)) + (((1/32 : K) * (p.P ^ 2)) * (p.X ^ 2))) + (((3/128 : K) * (p.param 0)) * (p.P ^ 3))) + ((((-11/64 : K) * p.L) * p.X) * (p.P ^ 2))) + ((((-7/32 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 2))) + ((((-5/32 : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + (((((-5/32 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 2))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi9 : ((((((((-1/16 : K) * (p.L ^ 2)) * (p.P ^ 3)) + (((-1/64 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-11/64 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((-7/32 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((-5/32 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + (((((-23/128 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 3))) = 0 ↔ (((((((((-1/16 : K) * (p.L ^ 2)) * (p.P ^ 2)) + (((1/32 : K) * (p.P ^ 2)) * (p.X ^ 2))) + (((3/128 : K) * (p.param 0)) * (p.P ^ 3))) + ((((-11/64 : K) * p.L) * p.X) * (p.P ^ 2))) + ((((-7/32 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 2))) + ((((-5/32 : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + (((((-5/32 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 2))) = 0 :=
    hs8 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hs10 : ((((((((1/2 : K) * (p.P ^ 4)) * (p.X ^ 2)) + (((2 : K) * (p.L ^ 2)) * (p.P ^ 4))) + ((((-1 : K) * p.L) * p.X) * (p.P ^ 4))) + ((((5 : K) * (p.L ^ 2)) * (p.P ^ 4)) * ((p.m : K) ^ 2))) + ((((7 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 4))) + (((((-2 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 4))) = p.P^1 * (((((((((1/2 : K) * (p.param 0)) * (p.P ^ 4)) + (((2 : K) * (p.L ^ 2)) * (p.P ^ 3))) + (((3/2 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-1 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((5 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + ((((7 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3))) + (((((-3/2 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 3))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi11 : ((((((((1/2 : K) * (p.P ^ 4)) * (p.X ^ 2)) + (((2 : K) * (p.L ^ 2)) * (p.P ^ 4))) + ((((-1 : K) * p.L) * p.X) * (p.P ^ 4))) + ((((5 : K) * (p.L ^ 2)) * (p.P ^ 4)) * ((p.m : K) ^ 2))) + ((((7 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 4))) + (((((-2 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 4))) = 0 ↔ (((((((((1/2 : K) * (p.param 0)) * (p.P ^ 4)) + (((2 : K) * (p.L ^ 2)) * (p.P ^ 3))) + (((3/2 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-1 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((5 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + ((((7 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3))) + (((((-3/2 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 3))) = 0 :=
    hs10 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hs12 : ((((((((-6 : K) * (p.L ^ 2)) * (p.P ^ 6)) + (((-1/2 : K) * (p.P ^ 6)) * (p.X ^ 2))) + ((((-71/4 : K) * (p.L ^ 2)) * (p.P ^ 6)) * ((p.m : K) ^ 2))) + ((((-45/2 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 6))) + ((((3/2 : K) * p.L) * p.X) * (p.P ^ 6))) + (((((15/4 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 6))) = p.P^1 * (((((((((-6 : K) * (p.L ^ 2)) * (p.P ^ 5)) + (((-4 : K) * (p.P ^ 5)) * (p.X ^ 2))) + (((-7/4 : K) * (p.param 0)) * (p.P ^ 6))) + ((((-71/4 : K) * (p.L ^ 2)) * (p.P ^ 5)) * ((p.m : K) ^ 2))) + ((((-45/2 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 5))) + ((((3/2 : K) * p.L) * p.X) * (p.P ^ 5))) + (((((2 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 5))) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi13 : ((((((((-6 : K) * (p.L ^ 2)) * (p.P ^ 6)) + (((-1/2 : K) * (p.P ^ 6)) * (p.X ^ 2))) + ((((-71/4 : K) * (p.L ^ 2)) * (p.P ^ 6)) * ((p.m : K) ^ 2))) + ((((-45/2 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 6))) + ((((3/2 : K) * p.L) * p.X) * (p.P ^ 6))) + (((((15/4 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 6))) = 0 ↔ (((((((((-6 : K) * (p.L ^ 2)) * (p.P ^ 5)) + (((-4 : K) * (p.P ^ 5)) * (p.X ^ 2))) + (((-7/4 : K) * (p.param 0)) * (p.P ^ 6))) + ((((-71/4 : K) * (p.L ^ 2)) * (p.P ^ 5)) * ((p.m : K) ^ 2))) + ((((-45/2 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 5))) + ((((3/2 : K) * p.L) * p.X) * (p.P ^ 5))) + (((((2 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 5))) = 0 :=
    hs12 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hs14 : (((-2 : K) * (p.X ^ 2)) + ((((-1 : K) * p.L) * p.X) * (p.m : K))) = p.P^1 * (p.param 0) := by
    rw [sol5] <;> field_simp [hn4] <;> ring
  have hi15 : (((-2 : K) * (p.X ^ 2)) + ((((-1 : K) * p.L) * p.X) * (p.m : K))) = 0 ↔ (p.param 0) = 0 :=
    hs14 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn4))
  have hg16 : p.X ≠ 0 := by
    intro hz
    apply (hi15.not.mpr hδ)
    calc (((-2 : K) * (p.X ^ 2)) + ((((-1 : K) * p.L) * p.X) * (p.m : K))) = p.X * (((-2 : K) * p.X) + (((-1 : K) * p.L) * (p.m : K))) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn17 : p.X ≠ 0 := by
    have h : ((1 : K) * p.X^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg16))
    convert h using 1 <;> ring
  let ratio := p.L / p.X
  have ratio_eq : p.L = ratio*p.X := (div_mul_cancel₀ p.L hn17).symm
  have hs18 : ((((((((-1/64 : K) * (p.P ^ 3)) * (p.X ^ 2)) + ((((-11/64 : K) * ratio) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-1/16 : K) * (p.P ^ 3)) * (ratio ^ 2)) * (p.X ^ 2))) + (((((-23/128 : K) * ratio) * (p.m : K)) * (p.P ^ 3)) * (p.X ^ 2))) + (((((-7/32 : K) * (p.m : K)) * (p.P ^ 3)) * (ratio ^ 2)) * (p.X ^ 2))) + (((((-5/32 : K) * (p.P ^ 3)) * (ratio ^ 2)) * (p.X ^ 2)) * ((p.m : K) ^ 2))) = (1 : K)^2 * ((((((((-1/16 : K) * (p.L ^ 2)) * (p.P ^ 3)) + (((-1/64 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-11/64 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((-7/32 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((-5/32 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + (((((-23/128 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 3))) := by
    rw [ratio_eq] <;> field_simp [one_ne_zero] <;> ring
  have hi19 : ((((((((-1/64 : K) * (p.P ^ 3)) * (p.X ^ 2)) + ((((-11/64 : K) * ratio) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-1/16 : K) * (p.P ^ 3)) * (ratio ^ 2)) * (p.X ^ 2))) + (((((-23/128 : K) * ratio) * (p.m : K)) * (p.P ^ 3)) * (p.X ^ 2))) + (((((-7/32 : K) * (p.m : K)) * (p.P ^ 3)) * (ratio ^ 2)) * (p.X ^ 2))) + (((((-5/32 : K) * (p.P ^ 3)) * (ratio ^ 2)) * (p.X ^ 2)) * ((p.m : K) ^ 2))) = 0 ↔ ((((((((-1/16 : K) * (p.L ^ 2)) * (p.P ^ 3)) + (((-1/64 : K) * (p.P ^ 3)) * (p.X ^ 2))) + ((((-11/64 : K) * p.L) * p.X) * (p.P ^ 3))) + ((((-7/32 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 3))) + ((((-5/32 : K) * (p.L ^ 2)) * (p.P ^ 3)) * ((p.m : K) ^ 2))) + (((((-23/128 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 3))) = 0 :=
    hs18 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 2 one_ne_zero))
  have hs20 : ((((((((1/2 : K) * (p.P ^ 4)) * (p.X ^ 2)) + ((((-1 : K) * ratio) * (p.P ^ 4)) * (p.X ^ 2))) + ((((2 : K) * (p.P ^ 4)) * (ratio ^ 2)) * (p.X ^ 2))) + (((((-2 : K) * ratio) * (p.m : K)) * (p.P ^ 4)) * (p.X ^ 2))) + (((((5 : K) * (p.P ^ 4)) * (ratio ^ 2)) * (p.X ^ 2)) * ((p.m : K) ^ 2))) + (((((7 : K) * (p.m : K)) * (p.P ^ 4)) * (ratio ^ 2)) * (p.X ^ 2))) = (1 : K)^2 * ((((((((1/2 : K) * (p.P ^ 4)) * (p.X ^ 2)) + (((2 : K) * (p.L ^ 2)) * (p.P ^ 4))) + ((((-1 : K) * p.L) * p.X) * (p.P ^ 4))) + ((((5 : K) * (p.L ^ 2)) * (p.P ^ 4)) * ((p.m : K) ^ 2))) + ((((7 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 4))) + (((((-2 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 4))) := by
    rw [ratio_eq] <;> field_simp [one_ne_zero] <;> ring
  have hi21 : ((((((((1/2 : K) * (p.P ^ 4)) * (p.X ^ 2)) + ((((-1 : K) * ratio) * (p.P ^ 4)) * (p.X ^ 2))) + ((((2 : K) * (p.P ^ 4)) * (ratio ^ 2)) * (p.X ^ 2))) + (((((-2 : K) * ratio) * (p.m : K)) * (p.P ^ 4)) * (p.X ^ 2))) + (((((5 : K) * (p.P ^ 4)) * (ratio ^ 2)) * (p.X ^ 2)) * ((p.m : K) ^ 2))) + (((((7 : K) * (p.m : K)) * (p.P ^ 4)) * (ratio ^ 2)) * (p.X ^ 2))) = 0 ↔ ((((((((1/2 : K) * (p.P ^ 4)) * (p.X ^ 2)) + (((2 : K) * (p.L ^ 2)) * (p.P ^ 4))) + ((((-1 : K) * p.L) * p.X) * (p.P ^ 4))) + ((((5 : K) * (p.L ^ 2)) * (p.P ^ 4)) * ((p.m : K) ^ 2))) + ((((7 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 4))) + (((((-2 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 4))) = 0 :=
    hs20 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 2 one_ne_zero))
  have hs22 : ((((((((-1/2 : K) * (p.P ^ 6)) * (p.X ^ 2)) + ((((-6 : K) * (p.P ^ 6)) * (ratio ^ 2)) * (p.X ^ 2))) + ((((3/2 : K) * ratio) * (p.P ^ 6)) * (p.X ^ 2))) + (((((-71/4 : K) * (p.P ^ 6)) * (ratio ^ 2)) * (p.X ^ 2)) * ((p.m : K) ^ 2))) + (((((-45/2 : K) * (p.m : K)) * (p.P ^ 6)) * (ratio ^ 2)) * (p.X ^ 2))) + (((((15/4 : K) * ratio) * (p.m : K)) * (p.P ^ 6)) * (p.X ^ 2))) = (1 : K)^2 * ((((((((-6 : K) * (p.L ^ 2)) * (p.P ^ 6)) + (((-1/2 : K) * (p.P ^ 6)) * (p.X ^ 2))) + ((((-71/4 : K) * (p.L ^ 2)) * (p.P ^ 6)) * ((p.m : K) ^ 2))) + ((((-45/2 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 6))) + ((((3/2 : K) * p.L) * p.X) * (p.P ^ 6))) + (((((15/4 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 6))) := by
    rw [ratio_eq] <;> field_simp [one_ne_zero] <;> ring
  have hi23 : ((((((((-1/2 : K) * (p.P ^ 6)) * (p.X ^ 2)) + ((((-6 : K) * (p.P ^ 6)) * (ratio ^ 2)) * (p.X ^ 2))) + ((((3/2 : K) * ratio) * (p.P ^ 6)) * (p.X ^ 2))) + (((((-71/4 : K) * (p.P ^ 6)) * (ratio ^ 2)) * (p.X ^ 2)) * ((p.m : K) ^ 2))) + (((((-45/2 : K) * (p.m : K)) * (p.P ^ 6)) * (ratio ^ 2)) * (p.X ^ 2))) + (((((15/4 : K) * ratio) * (p.m : K)) * (p.P ^ 6)) * (p.X ^ 2))) = 0 ↔ ((((((((-6 : K) * (p.L ^ 2)) * (p.P ^ 6)) + (((-1/2 : K) * (p.P ^ 6)) * (p.X ^ 2))) + ((((-71/4 : K) * (p.L ^ 2)) * (p.P ^ 6)) * ((p.m : K) ^ 2))) + ((((-45/2 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 6))) + ((((3/2 : K) * p.L) * p.X) * (p.P ^ 6))) + (((((15/4 : K) * p.L) * p.X) * (p.m : K)) * (p.P ^ 6))) = 0 :=
    hs22 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 2 one_ne_zero))
  have hs24 : (((-2 : K) * (p.X ^ 2)) + ((((-1 : K) * ratio) * (p.m : K)) * (p.X ^ 2))) = (1 : K)^1 * (((-2 : K) * (p.X ^ 2)) + ((((-1 : K) * p.L) * p.X) * (p.m : K))) := by
    rw [ratio_eq] <;> field_simp [one_ne_zero] <;> ring
  have hi25 : (((-2 : K) * (p.X ^ 2)) + ((((-1 : K) * ratio) * (p.m : K)) * (p.X ^ 2))) = 0 ↔ (((-2 : K) * (p.X ^ 2)) + ((((-1 : K) * p.L) * p.X) * (p.m : K))) = 0 :=
    hs24 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 one_ne_zero))
  have hg26 : p.X ≠ 0 := by
    intro hz
    apply (hi25.not.mpr (hi15.not.mpr hδ))
    calc (((-2 : K) * (p.X ^ 2)) + ((((-1 : K) * ratio) * (p.m : K)) * (p.X ^ 2))) = p.X * (((-2 : K) * p.X) + ((((-1 : K) * ratio) * p.X) * (p.m : K))) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg27 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn28 : (((-1/128 : K) * (p.P ^ 3)) * (p.X ^ 2)) ≠ 0 := by
    have h : (((-1/128 : K) * p.X^2) * p.P^3) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 2 hg26)) (pow_ne_zero 3 hg27))
    convert h using 1 <;> ring
  have eq29 : ((((((2 : K) + ((8 : K) * (ratio ^ 2))) + ((22 : K) * ratio)) + (((20 : K) * (ratio ^ 2)) * ((p.m : K) ^ 2))) + (((23 : K) * ratio) * (p.m : K))) + (((28 : K) * (p.m : K)) * (ratio ^ 2))) = 0 := by
    apply (mul_eq_zero.mp (_ : (((-1/128 : K) * (p.P ^ 3)) * (p.X ^ 2)) * ((((((2 : K) + ((8 : K) * (ratio ^ 2))) + ((22 : K) * ratio)) + (((20 : K) * (ratio ^ 2)) * ((p.m : K) ^ 2))) + (((23 : K) * ratio) * (p.m : K))) + (((28 : K) * (p.m : K)) * (ratio ^ 2))) = 0)).resolve_left hn28
    linear_combination (hi19.2 (hi9.2 fF))
  have hg30 : p.X ≠ 0 := by
    intro hz
    apply (hi25.not.mpr (hi15.not.mpr hδ))
    calc (((-2 : K) * (p.X ^ 2)) + ((((-1 : K) * ratio) * (p.m : K)) * (p.X ^ 2))) = p.X * (((-2 : K) * p.X) + ((((-1 : K) * ratio) * p.X) * (p.m : K))) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg31 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn32 : (((1/2 : K) * (p.P ^ 4)) * (p.X ^ 2)) ≠ 0 := by
    have h : (((1/2 : K) * p.X^2) * p.P^4) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 2 hg30)) (pow_ne_zero 4 hg31))
    convert h using 1 <;> ring
  have eq33 : ((((((1 : K) + ((-2 : K) * ratio)) + ((4 : K) * (ratio ^ 2))) + (((-4 : K) * ratio) * (p.m : K))) + (((10 : K) * (ratio ^ 2)) * ((p.m : K) ^ 2))) + (((14 : K) * (p.m : K)) * (ratio ^ 2))) = 0 := by
    apply (mul_eq_zero.mp (_ : (((1/2 : K) * (p.P ^ 4)) * (p.X ^ 2)) * ((((((1 : K) + ((-2 : K) * ratio)) + ((4 : K) * (ratio ^ 2))) + (((-4 : K) * ratio) * (p.m : K))) + (((10 : K) * (ratio ^ 2)) * ((p.m : K) ^ 2))) + (((14 : K) * (p.m : K)) * (ratio ^ 2))) = 0)).resolve_left hn32
    linear_combination (hi21.2 (hi11.2 fW))
  have hg34 : p.X ≠ 0 := by
    intro hz
    apply (hi25.not.mpr (hi15.not.mpr hδ))
    calc (((-2 : K) * (p.X ^ 2)) + ((((-1 : K) * ratio) * (p.m : K)) * (p.X ^ 2))) = p.X * (((-2 : K) * p.X) + ((((-1 : K) * ratio) * p.X) * (p.m : K))) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg35 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn36 : (((-1/4 : K) * (p.P ^ 6)) * (p.X ^ 2)) ≠ 0 := by
    have h : (((-1/4 : K) * p.X^2) * p.P^6) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 2 hg34)) (pow_ne_zero 6 hg35))
    convert h using 1 <;> ring
  have eq37 : ((((((2 : K) + ((-6 : K) * ratio)) + ((24 : K) * (ratio ^ 2))) + (((-15 : K) * ratio) * (p.m : K))) + (((71 : K) * (ratio ^ 2)) * ((p.m : K) ^ 2))) + (((90 : K) * (p.m : K)) * (ratio ^ 2))) = 0 := by
    apply (mul_eq_zero.mp (_ : (((-1/4 : K) * (p.P ^ 6)) * (p.X ^ 2)) * ((((((2 : K) + ((-6 : K) * ratio)) + ((24 : K) * (ratio ^ 2))) + (((-15 : K) * ratio) * (p.m : K))) + (((71 : K) * (ratio ^ 2)) * ((p.m : K) ^ 2))) + (((90 : K) * (p.m : K)) * (ratio ^ 2))) = 0)).resolve_left hn36
    linear_combination (hi23.2 (hi13.2 fA))
  have hn38 : (1 : K) ≠ 0 := by
    have h : (1 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have ht39 : (1 : K) ^ 1 = 0 := by
    linear_combination ((((((((-4608455113/13466262810 : K) + ((-586102149/897750854 : K) * (p.m : K))) + ((-94536608/1346626281 : K) * (ratio ^ 2))) + ((209840922/320625305 : K) * ratio)) + (((-52778988/448875427 : K) * (p.m : K)) * (ratio ^ 2))) + (((769977333/448875427 : K) * ratio) * ((p.m : K) ^ 2))) + (((9693564733/4488754270 : K) * ratio) * (p.m : K)))) * eq29 + ((((((((15942383477/6733131405 : K) + ((189073216/1346626281 : K) * (ratio ^ 2))) + ((586102149/448875427 : K) * (p.m : K))) + ((92813534876/6733131405 : K) * ratio)) + (((105557976/448875427 : K) * (p.m : K)) * (ratio ^ 2))) + (((12114200741/320625305 : K) * ratio) * (p.m : K))) + (((22214420667/897750854 : K) * ratio) * ((p.m : K) ^ 2)))) * eq33 + (((((-6529/19110 : K) + ((-3285147128/1346626281 : K) * ratio)) + (((-1781290845/448875427 : K) * ratio) * ((p.m : K) ^ 2))) + (((-222892821/34528879 : K) * ratio) * (p.m : K)))) * eq37
  exact False.elim (hn38 (pow_eq_zero ht39))

/-- polar slope strict. -/
private theorem leaf11 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hX : p.X ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : 0 < p.m)
    (c1 : (p.b + ((-1 : ℚ) * p.m)) = 0)
    (c2 : 0 ≤ p.q)
    (c3 : 0 < (((-2 : ℚ) + p.q) + ((-2 : ℚ) * p.m))) : PolarResult p := by
  have hc : InCell p.m p.b p.q polar11Basis := by
    intro v hv
    simp only [polar11Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : polar11M.value p.env = (p.m : K) := by
    change (p.m : K) = (p.m : K)
    exact_mod_cast (show p.m = p.m by linarith)
  have hbSub : polar11B.value p.env = (p.b : K) := by
    change (p.m : K) = (p.b : K)
    exact_mod_cast (show p.m = p.b by linarith)
  have hqSub : polar11Q.value p.env = (p.q : K) := by
    change (p.q : K) = (p.q : K)
    exact_mod_cast (show p.q = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub polar11S (by decide +kernel)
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

theorem classify (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hX : p.X ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : 0 < p.m) (c1 : (p.b + ((-1 : ℚ) * p.m)) = 0) (c2 : 0 ≤ p.q) : PolarResult p := by
  rcases lt_trichotomy (((-2 : ℚ) + p.q) + ((-2 : ℚ) * p.m)) 0 with try1 | try1 | try1
  · rcases lt_trichotomy ((-1 : ℚ) + p.m) 0 with try2 | try2 | try2
    · rcases lt_trichotomy ((-1 : ℚ) + p.q) 0 with try3 | try3 | try3
      · apply leaf0 p sys hδ hh hX hP <;> linarith
      · apply leaf1 p sys hδ hh hX hP <;> linarith
      · apply leaf2 p sys hδ hh hX hP <;> linarith
    · rcases lt_trichotomy ((-1 : ℚ) + p.q) 0 with try3 | try3 | try3
      · rcases lt_trichotomy p.q 0 with try4 | try4 | try4
        · exfalso; linarith
        · apply leaf3 p sys hδ hh hX hP <;> linarith
        · apply leaf4 p sys hδ hh hX hP <;> linarith
      · apply leaf5 p sys hδ hh hX hP <;> linarith
      · apply leaf6 p sys hδ hh hX hP <;> linarith
    · rcases lt_trichotomy (p.q + ((-1 : ℚ) * p.m)) 0 with try3 | try3 | try3
      · apply leaf7 p sys hδ hh hX hP <;> linarith
      · apply leaf8 p sys hδ hh hX hP <;> linarith
      · apply leaf9 p sys hδ hh hX hP <;> linarith
  · apply leaf10 p sys hδ hh hX hP <;> linarith
  · apply leaf11 p sys hδ hh hX hP <;> linarith

end QS.GermPole.CoverPolar
