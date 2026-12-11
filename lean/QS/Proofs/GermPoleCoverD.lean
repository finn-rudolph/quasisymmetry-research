module

public import QS.Proofs.GermPoleResults
public import QS.Data.GermPoleCoverD
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Generated from cert_D.json. Face identities, guarded substitutions and
cofactors are checked over the entire rational cell. -/
public section
namespace QS.GermPole.CoverD
open Data
variable {K : Type*} [Field K] [CharZero K]

set_option maxRecDepth 16384
-- Normalization of the larger polarized faces and their cofactors.
set_option maxHeartbeats 8000000

/-- small quadrupole. -/
private theorem leaf0 (p : Point K) (sys : FaceSystem .D p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hL : p.L ≠ 0) (hX : p.X ≠ 0) (hP : p.P ≠ 0) (hCross : (p.m : K)*p.L+2*p.X = 0)
    (c0 : 0 < ((-1 : ℚ) + p.m))
    (c1 : (p.b + ((-1 : ℚ) * p.m)) = 0)
    (c2 : 0 < (p.m + ((-1 : ℚ) * p.q)))
    (c3 : 0 < (((2 : ℚ) + ((-1 : ℚ) * p.m)) + ((-1 : ℚ) * p.q))) : False := by
  have hc : InCell p.m p.b p.q D0Basis := by
    intro v hv
    simp only [D0Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : D0M.value p.env = (p.m : K) := by
    change (p.m : K) = (p.m : K)
    exact_mod_cast (show p.m = p.m by linarith)
  have hbSub : D0B.value p.env = (p.b : K) := by
    change (p.m : K) = (p.b : K)
    exact_mod_cast (show p.m = p.b by linarith)
  have hqSub : D0Q.value p.env = (p.q : K) := by
    change (p.q : K) = (p.q : K)
    exact_mod_cast (show p.q = p.q by linarith)
  have fW := FaceRecord.sound sys hc hmSub hbSub hqSub D0W (by decide +kernel)
  change (((((((((-2 : ℚ) : K) * (p.L ^ 3)) + (((10 : ℚ) : K) * (p.X ^ 3))) + ((((1/2 : ℚ) : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + ((((-1 : ℚ) : K) * (p.m : K)) * (p.L ^ 3))) + ((((-20 : ℚ) : K) * p.L) * (p.X ^ 2))) + ((((10 : ℚ) : K) * p.X) * (p.L ^ 2))) + (((((3/2 : ℚ) : K) * p.X) * (p.m : K)) * (p.L ^ 2))) = 0 at fW
  push_cast at fW
  have hCross0 : (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 := by
    linear_combination hCross
  have hn1 : (2 : K) ≠ 0 := by
    have h : (2 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol2 : p.X = (((-1 : K) * p.L) * (p.m : K)) / (2 : K) := by
    apply (eq_div_iff hn1).2
    linear_combination hCross0
  have hs3 : (((((-16 : K) * (p.L ^ 3)) + (((-48 : K) * (p.m : K)) * (p.L ^ 3))) + (((-42 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((-10 : K) * (p.L ^ 3)) * ((p.m : K) ^ 3))) = (2 : K)^3 * ((((((((-2 : K) * (p.L ^ 3)) + ((10 : K) * (p.X ^ 3))) + (((1/2 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((-1 : K) * (p.m : K)) * (p.L ^ 3))) + (((-20 : K) * p.L) * (p.X ^ 2))) + (((10 : K) * p.X) * (p.L ^ 2))) + ((((3/2 : K) * p.X) * (p.m : K)) * (p.L ^ 2))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi4 : (((((-16 : K) * (p.L ^ 3)) + (((-48 : K) * (p.m : K)) * (p.L ^ 3))) + (((-42 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((-10 : K) * (p.L ^ 3)) * ((p.m : K) ^ 3))) = 0 ↔ ((((((((-2 : K) * (p.L ^ 3)) + ((10 : K) * (p.X ^ 3))) + (((1/2 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((-1 : K) * (p.m : K)) * (p.L ^ 3))) + (((-20 : K) * p.L) * (p.X ^ 2))) + (((10 : K) * p.X) * (p.L ^ 2))) + ((((3/2 : K) * p.X) * (p.m : K)) * (p.L ^ 2))) = 0 :=
    hs3 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 3 hn1))
  have hs5 : (0 : K) = (2 : K)^1 * (((2 : K) * p.X) + (p.L * (p.m : K))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi6 : (0 : K) = 0 ↔ (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 :=
    hs5 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hs7 : (((-1 : K) * p.L) * (p.m : K)) = (2 : K)^1 * p.X := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi8 : (((-1 : K) * p.L) * (p.m : K)) = 0 ↔ p.X = 0 :=
    hs7 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hg9 : ((1 : K) + (p.m : K)) ≠ 0 := by
    have hp : 0 < ((1 : ℚ) + p.m) := by
      linarith
    exact_mod_cast (show ((1 : ℚ) + p.m) ≠ 0 by linarith)
  have hg10 : p.L ≠ 0 := by
    intro hz
    apply hL
    calc p.L = p.L * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg11 : (((8 : K) + ((5 : K) * ((p.m : K) ^ 2))) + ((16 : K) * (p.m : K))) ≠ 0 := by
    have hp : 0 < (((8 : ℚ) + ((5 : ℚ) * (p.m ^ 2))) + ((16 : ℚ) * p.m)) := by
      have hs12 : 0 < p.m := by linarith
      calc 0 < (((8 : ℚ) + ((5 : ℚ) * (p.m ^ 2))) + ((16 : ℚ) * p.m)) := by positivity
           _ = _ := by ring
    exact_mod_cast (show (((8 : ℚ) + ((5 : ℚ) * (p.m ^ 2))) + ((16 : ℚ) * p.m)) ≠ 0 by linarith)
  have hn13 : (((((-16 : K) * (p.L ^ 3)) + (((-48 : K) * (p.m : K)) * (p.L ^ 3))) + (((-42 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((-10 : K) * (p.L ^ 3)) * ((p.m : K) ^ 3))) ≠ 0 := by
    have h : ((((-2 : K) * ((1 : K) + (p.m : K))^1) * p.L^3) * (((8 : K) + ((5 : K) * ((p.m : K) ^ 2))) + ((16 : K) * (p.m : K)))^1) ≠ 0 := (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg9)) (pow_ne_zero 3 hg10)) (pow_ne_zero 1 hg11))
    convert h using 1 <;> ring
  have eq14 : (1 : K) = 0 := by
    apply (mul_eq_zero.mp (_ : (((((-16 : K) * (p.L ^ 3)) + (((-48 : K) * (p.m : K)) * (p.L ^ 3))) + (((-42 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((-10 : K) * (p.L ^ 3)) * ((p.m : K) ^ 3))) * (1 : K) = 0)).resolve_left hn13
    linear_combination (hi4.2 fW)
  have hn15 : (1 : K) ≠ 0 := by
    have h : (1 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have ht16 : (1 : K) ^ 1 = 0 := by
    linear_combination ((1 : K)) * eq14
  exact False.elim (hn15 (pow_eq_zero ht16))

/-- quadrupole tie. -/
private theorem leaf1 (p : Point K) (sys : FaceSystem .D p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hL : p.L ≠ 0) (hX : p.X ≠ 0) (hP : p.P ≠ 0) (hCross : (p.m : K)*p.L+2*p.X = 0)
    (c0 : 0 < ((-1 : ℚ) + p.m))
    (c1 : (p.b + ((-1 : ℚ) * p.m)) = 0)
    (c2 : 0 < (p.m + ((-1 : ℚ) * p.q)))
    (c3 : (((-2 : ℚ) + p.m) + p.q) = 0) : False := by
  have hc : InCell p.m p.b p.q D1Basis := by
    intro v hv
    simp only [D1Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : D1M.value p.env = (p.m : K) := by
    change (p.m : K) = (p.m : K)
    exact_mod_cast (show p.m = p.m by linarith)
  have hbSub : D1B.value p.env = (p.b : K) := by
    change (p.m : K) = (p.b : K)
    exact_mod_cast (show p.m = p.b by linarith)
  have hqSub : D1Q.value p.env = (p.q : K) := by
    change (((2 : ℚ) : K) + (((-1 : ℚ) : K) * (p.m : K))) = (p.q : K)
    exact_mod_cast (show ((2 : ℚ) + ((-1 : ℚ) * p.m)) = p.q by linarith)
  have fW := FaceRecord.sound sys hc hmSub hbSub hqSub D1W (by decide +kernel)
  change ((((((((((((((((((((-2 : ℚ) : K) * (p.L ^ 3)) + (((10 : ℚ) : K) * (p.X ^ 3))) + ((((1/2 : ℚ) : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + ((((-1 : ℚ) : K) * (p.m : K)) * (p.L ^ 3))) + ((((-504 : ℚ) : K) * p.P) * (p.X ^ 4))) + ((((-20 : ℚ) : K) * p.L) * (p.X ^ 2))) + ((((10 : ℚ) : K) * p.X) * (p.L ^ 2))) + ((((16 : ℚ) : K) * p.P) * (p.L ^ 4))) + (((((-80 : ℚ) : K) * p.P) * p.X) * (p.L ^ 3))) + (((((-16 : ℚ) : K) * p.P) * (p.L ^ 4)) * ((p.m : K) ^ 2))) + (((((-4 : ℚ) : K) * p.P) * (p.L ^ 4)) * ((p.m : K) ^ 3))) + (((((96 : ℚ) : K) * p.L) * p.P) * (p.X ^ 3))) + (((((144 : ℚ) : K) * p.P) * (p.L ^ 2)) * (p.X ^ 2))) + (((((3/2 : ℚ) : K) * p.X) * (p.m : K)) * (p.L ^ 2))) + ((((((-108 : ℚ) : K) * p.P) * (p.m : K)) * (p.L ^ 2)) * (p.X ^ 2))) + ((((((4 : ℚ) : K) * p.L) * p.P) * (p.m : K)) * (p.X ^ 3))) + ((((((26 : ℚ) : K) * p.P) * p.X) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + ((((((40 : ℚ) : K) * p.P) * p.X) * (p.m : K)) * (p.L ^ 3))) = 0 at fW
  push_cast at fW
  have fB := FaceRecord.sound sys hc hmSub hbSub hqSub D1B (by decide +kernel)
  change ((((((((((((((((((((((((((((((((((((((((-240 : ℚ) : K) * (p.X ^ 5)) + (((2 : ℚ) : K) * (p.L ^ 5))) + ((((-22 : ℚ) : K) * p.X) * (p.L ^ 4))) + ((((-16 : ℚ) : K) * p.P) * (p.L ^ 6))) + ((((6 : ℚ) : K) * (p.m : K)) * (p.L ^ 5))) + ((((121 : ℚ) : K) * (p.L ^ 3)) * (p.X ^ 2))) + ((((595 : ℚ) : K) * p.L) * (p.X ^ 4))) + ((((31320 : ℚ) : K) * p.P) * (p.X ^ 6))) + ((((-757/2 : ℚ) : K) * (p.L ^ 2)) * (p.X ^ 3))) + ((((-7/4 : ℚ) : K) * (p.L ^ 5)) * ((p.m : K) ^ 3))) + ((((-3/4 : ℚ) : K) * (p.L ^ 5)) * ((p.m : K) ^ 4))) + ((((7/2 : ℚ) : K) * (p.L ^ 5)) * ((p.m : K) ^ 2))) + (((((-16948 : ℚ) : K) * p.L) * p.P) * (p.X ^ 5))) + (((((-936 : ℚ) : K) * p.P) * (p.L ^ 4)) * (p.X ^ 2))) + (((((-40 : ℚ) : K) * p.P) * (p.m : K)) * (p.L ^ 6))) + (((((3 : ℚ) : K) * p.X) * (p.L ^ 4)) * ((p.m : K) ^ 3))) + (((((12 : ℚ) : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 2))) + (((((12 : ℚ) : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 5))) + (((((56 : ℚ) : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 4))) + (((((84 : ℚ) : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 3))) + (((((176 : ℚ) : K) * p.P) * p.X) * (p.L ^ 5))) + (((((2428 : ℚ) : K) * p.P) * (p.L ^ 3)) * (p.X ^ 3))) + (((((-115/2 : ℚ) : K) * (p.m : K)) * (p.L ^ 2)) * (p.X ^ 3))) + (((((-75/2 : ℚ) : K) * p.X) * (p.m : K)) * (p.L ^ 4))) + (((((-17/2 : ℚ) : K) * p.X) * (p.L ^ 4)) * ((p.m : K) ^ 2))) + (((((-3/2 : ℚ) : K) * (p.L ^ 3)) * (p.X ^ 2)) * ((p.m : K) ^ 2))) + (((((351/4 : ℚ) : K) * (p.m : K)) * (p.L ^ 3)) * (p.X ^ 2))) + ((((((-2394 : ℚ) : K) * p.P) * (p.m : K)) * (p.L ^ 3)) * (p.X ^ 3))) + ((((((-1277 : ℚ) : K) * p.P) * (p.L ^ 3)) * (p.X ^ 3)) * ((p.m : K) ^ 2))) + ((((((-332 : ℚ) : K) * p.P) * p.X) * (p.L ^ 5)) * ((p.m : K) ^ 3))) + ((((((-268 : ℚ) : K) * p.P) * p.X) * (p.L ^ 5)) * ((p.m : K) ^ 2))) + ((((((-84 : ℚ) : K) * p.P) * p.X) * (p.L ^ 5)) * ((p.m : K) ^ 4))) + ((((((56 : ℚ) : K) * p.P) * (p.m : K)) * (p.L ^ 4)) * (p.X ^ 2))) + ((((((188 : ℚ) : K) * p.P) * p.X) * (p.m : K)) * (p.L ^ 5))) + ((((((355 : ℚ) : K) * p.P) * (p.L ^ 4)) * (p.X ^ 2)) * ((p.m : K) ^ 3))) + ((((((1093 : ℚ) : K) * p.P) * (p.L ^ 4)) * (p.X ^ 2)) * ((p.m : K) ^ 2))) + ((((((1200 : ℚ) : K) * p.L) * p.P) * (p.m : K)) * (p.X ^ 5))) + ((((((4510 : ℚ) : K) * p.P) * (p.m : K)) * (p.L ^ 2)) * (p.X ^ 4))) = 0 at fB
  push_cast at fB
  have hCross0 : (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 := by
    linear_combination hCross
  have hn1 : (2 : K) ≠ 0 := by
    have h : (2 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol2 : p.X = (((-1 : K) * p.L) * (p.m : K)) / (2 : K) := by
    apply (eq_div_iff hn1).2
    linear_combination hCross0
  have hs3 : (((((((((-32 : K) * (p.L ^ 3)) + (((-96 : K) * (p.m : K)) * (p.L ^ 3))) + (((-84 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((-20 : K) * (p.L ^ 3)) * ((p.m : K) ^ 3))) + (((256 : K) * p.P) * (p.L ^ 4))) + ((((-896 : K) * p.P) * (p.L ^ 4)) * ((p.m : K) ^ 3))) + ((((-512 : K) * p.P) * (p.L ^ 4)) * ((p.m : K) ^ 4))) + ((((640 : K) * p.P) * (p.m : K)) * (p.L ^ 4))) = (2 : K)^4 * (((((((((((((((((((-2 : K) * (p.L ^ 3)) + ((10 : K) * (p.X ^ 3))) + (((1/2 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((-1 : K) * (p.m : K)) * (p.L ^ 3))) + (((-504 : K) * p.P) * (p.X ^ 4))) + (((-20 : K) * p.L) * (p.X ^ 2))) + (((10 : K) * p.X) * (p.L ^ 2))) + (((16 : K) * p.P) * (p.L ^ 4))) + ((((-80 : K) * p.P) * p.X) * (p.L ^ 3))) + ((((-16 : K) * p.P) * (p.L ^ 4)) * ((p.m : K) ^ 2))) + ((((-4 : K) * p.P) * (p.L ^ 4)) * ((p.m : K) ^ 3))) + ((((96 : K) * p.L) * p.P) * (p.X ^ 3))) + ((((144 : K) * p.P) * (p.L ^ 2)) * (p.X ^ 2))) + ((((3/2 : K) * p.X) * (p.m : K)) * (p.L ^ 2))) + (((((-108 : K) * p.P) * (p.m : K)) * (p.L ^ 2)) * (p.X ^ 2))) + (((((4 : K) * p.L) * p.P) * (p.m : K)) * (p.X ^ 3))) + (((((26 : K) * p.P) * p.X) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((((40 : K) * p.P) * p.X) * (p.m : K)) * (p.L ^ 3))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi4 : (((((((((-32 : K) * (p.L ^ 3)) + (((-96 : K) * (p.m : K)) * (p.L ^ 3))) + (((-84 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((-20 : K) * (p.L ^ 3)) * ((p.m : K) ^ 3))) + (((256 : K) * p.P) * (p.L ^ 4))) + ((((-896 : K) * p.P) * (p.L ^ 4)) * ((p.m : K) ^ 3))) + ((((-512 : K) * p.P) * (p.L ^ 4)) * ((p.m : K) ^ 4))) + ((((640 : K) * p.P) * (p.m : K)) * (p.L ^ 4))) = 0 ↔ (((((((((((((((((((-2 : K) * (p.L ^ 3)) + ((10 : K) * (p.X ^ 3))) + (((1/2 : K) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((-1 : K) * (p.m : K)) * (p.L ^ 3))) + (((-504 : K) * p.P) * (p.X ^ 4))) + (((-20 : K) * p.L) * (p.X ^ 2))) + (((10 : K) * p.X) * (p.L ^ 2))) + (((16 : K) * p.P) * (p.L ^ 4))) + ((((-80 : K) * p.P) * p.X) * (p.L ^ 3))) + ((((-16 : K) * p.P) * (p.L ^ 4)) * ((p.m : K) ^ 2))) + ((((-4 : K) * p.P) * (p.L ^ 4)) * ((p.m : K) ^ 3))) + ((((96 : K) * p.L) * p.P) * (p.X ^ 3))) + ((((144 : K) * p.P) * (p.L ^ 2)) * (p.X ^ 2))) + ((((3/2 : K) * p.X) * (p.m : K)) * (p.L ^ 2))) + (((((-108 : K) * p.P) * (p.m : K)) * (p.L ^ 2)) * (p.X ^ 2))) + (((((4 : K) * p.L) * p.P) * (p.m : K)) * (p.X ^ 3))) + (((((26 : K) * p.P) * p.X) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((((40 : K) * p.P) * p.X) * (p.m : K)) * (p.L ^ 3))) = 0 :=
    hs3 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 4 hn1))
  have hs5 : ((((((((((((((128 : K) * (p.L ^ 5)) + (((-1024 : K) * p.P) * (p.L ^ 6))) + (((480 : K) * (p.L ^ 5)) * ((p.m : K) ^ 5))) + (((1088 : K) * (p.m : K)) * (p.L ^ 5))) + (((2672 : K) * (p.L ^ 5)) * ((p.m : K) ^ 4))) + (((3360 : K) * (p.L ^ 5)) * ((p.m : K) ^ 2))) + (((4592 : K) * (p.L ^ 5)) * ((p.m : K) ^ 3))) + ((((-20224 : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 2))) + ((((-8192 : K) * p.P) * (p.m : K)) * (p.L ^ 6))) + ((((-4576 : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 3))) + ((((28920 : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 6))) + ((((50848 : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 4))) + ((((71288 : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 5))) = (2 : K)^6 * (((((((((((((((((((((((((((((((((((((((-240 : K) * (p.X ^ 5)) + ((2 : K) * (p.L ^ 5))) + (((-22 : K) * p.X) * (p.L ^ 4))) + (((-16 : K) * p.P) * (p.L ^ 6))) + (((6 : K) * (p.m : K)) * (p.L ^ 5))) + (((121 : K) * (p.L ^ 3)) * (p.X ^ 2))) + (((595 : K) * p.L) * (p.X ^ 4))) + (((31320 : K) * p.P) * (p.X ^ 6))) + (((-757/2 : K) * (p.L ^ 2)) * (p.X ^ 3))) + (((-7/4 : K) * (p.L ^ 5)) * ((p.m : K) ^ 3))) + (((-3/4 : K) * (p.L ^ 5)) * ((p.m : K) ^ 4))) + (((7/2 : K) * (p.L ^ 5)) * ((p.m : K) ^ 2))) + ((((-16948 : K) * p.L) * p.P) * (p.X ^ 5))) + ((((-936 : K) * p.P) * (p.L ^ 4)) * (p.X ^ 2))) + ((((-40 : K) * p.P) * (p.m : K)) * (p.L ^ 6))) + ((((3 : K) * p.X) * (p.L ^ 4)) * ((p.m : K) ^ 3))) + ((((12 : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 2))) + ((((12 : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 5))) + ((((56 : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 4))) + ((((84 : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 3))) + ((((176 : K) * p.P) * p.X) * (p.L ^ 5))) + ((((2428 : K) * p.P) * (p.L ^ 3)) * (p.X ^ 3))) + ((((-115/2 : K) * (p.m : K)) * (p.L ^ 2)) * (p.X ^ 3))) + ((((-75/2 : K) * p.X) * (p.m : K)) * (p.L ^ 4))) + ((((-17/2 : K) * p.X) * (p.L ^ 4)) * ((p.m : K) ^ 2))) + ((((-3/2 : K) * (p.L ^ 3)) * (p.X ^ 2)) * ((p.m : K) ^ 2))) + ((((351/4 : K) * (p.m : K)) * (p.L ^ 3)) * (p.X ^ 2))) + (((((-2394 : K) * p.P) * (p.m : K)) * (p.L ^ 3)) * (p.X ^ 3))) + (((((-1277 : K) * p.P) * (p.L ^ 3)) * (p.X ^ 3)) * ((p.m : K) ^ 2))) + (((((-332 : K) * p.P) * p.X) * (p.L ^ 5)) * ((p.m : K) ^ 3))) + (((((-268 : K) * p.P) * p.X) * (p.L ^ 5)) * ((p.m : K) ^ 2))) + (((((-84 : K) * p.P) * p.X) * (p.L ^ 5)) * ((p.m : K) ^ 4))) + (((((56 : K) * p.P) * (p.m : K)) * (p.L ^ 4)) * (p.X ^ 2))) + (((((188 : K) * p.P) * p.X) * (p.m : K)) * (p.L ^ 5))) + (((((355 : K) * p.P) * (p.L ^ 4)) * (p.X ^ 2)) * ((p.m : K) ^ 3))) + (((((1093 : K) * p.P) * (p.L ^ 4)) * (p.X ^ 2)) * ((p.m : K) ^ 2))) + (((((1200 : K) * p.L) * p.P) * (p.m : K)) * (p.X ^ 5))) + (((((4510 : K) * p.P) * (p.m : K)) * (p.L ^ 2)) * (p.X ^ 4))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi6 : ((((((((((((((128 : K) * (p.L ^ 5)) + (((-1024 : K) * p.P) * (p.L ^ 6))) + (((480 : K) * (p.L ^ 5)) * ((p.m : K) ^ 5))) + (((1088 : K) * (p.m : K)) * (p.L ^ 5))) + (((2672 : K) * (p.L ^ 5)) * ((p.m : K) ^ 4))) + (((3360 : K) * (p.L ^ 5)) * ((p.m : K) ^ 2))) + (((4592 : K) * (p.L ^ 5)) * ((p.m : K) ^ 3))) + ((((-20224 : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 2))) + ((((-8192 : K) * p.P) * (p.m : K)) * (p.L ^ 6))) + ((((-4576 : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 3))) + ((((28920 : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 6))) + ((((50848 : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 4))) + ((((71288 : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 5))) = 0 ↔ (((((((((((((((((((((((((((((((((((((((-240 : K) * (p.X ^ 5)) + ((2 : K) * (p.L ^ 5))) + (((-22 : K) * p.X) * (p.L ^ 4))) + (((-16 : K) * p.P) * (p.L ^ 6))) + (((6 : K) * (p.m : K)) * (p.L ^ 5))) + (((121 : K) * (p.L ^ 3)) * (p.X ^ 2))) + (((595 : K) * p.L) * (p.X ^ 4))) + (((31320 : K) * p.P) * (p.X ^ 6))) + (((-757/2 : K) * (p.L ^ 2)) * (p.X ^ 3))) + (((-7/4 : K) * (p.L ^ 5)) * ((p.m : K) ^ 3))) + (((-3/4 : K) * (p.L ^ 5)) * ((p.m : K) ^ 4))) + (((7/2 : K) * (p.L ^ 5)) * ((p.m : K) ^ 2))) + ((((-16948 : K) * p.L) * p.P) * (p.X ^ 5))) + ((((-936 : K) * p.P) * (p.L ^ 4)) * (p.X ^ 2))) + ((((-40 : K) * p.P) * (p.m : K)) * (p.L ^ 6))) + ((((3 : K) * p.X) * (p.L ^ 4)) * ((p.m : K) ^ 3))) + ((((12 : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 2))) + ((((12 : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 5))) + ((((56 : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 4))) + ((((84 : K) * p.P) * (p.L ^ 6)) * ((p.m : K) ^ 3))) + ((((176 : K) * p.P) * p.X) * (p.L ^ 5))) + ((((2428 : K) * p.P) * (p.L ^ 3)) * (p.X ^ 3))) + ((((-115/2 : K) * (p.m : K)) * (p.L ^ 2)) * (p.X ^ 3))) + ((((-75/2 : K) * p.X) * (p.m : K)) * (p.L ^ 4))) + ((((-17/2 : K) * p.X) * (p.L ^ 4)) * ((p.m : K) ^ 2))) + ((((-3/2 : K) * (p.L ^ 3)) * (p.X ^ 2)) * ((p.m : K) ^ 2))) + ((((351/4 : K) * (p.m : K)) * (p.L ^ 3)) * (p.X ^ 2))) + (((((-2394 : K) * p.P) * (p.m : K)) * (p.L ^ 3)) * (p.X ^ 3))) + (((((-1277 : K) * p.P) * (p.L ^ 3)) * (p.X ^ 3)) * ((p.m : K) ^ 2))) + (((((-332 : K) * p.P) * p.X) * (p.L ^ 5)) * ((p.m : K) ^ 3))) + (((((-268 : K) * p.P) * p.X) * (p.L ^ 5)) * ((p.m : K) ^ 2))) + (((((-84 : K) * p.P) * p.X) * (p.L ^ 5)) * ((p.m : K) ^ 4))) + (((((56 : K) * p.P) * (p.m : K)) * (p.L ^ 4)) * (p.X ^ 2))) + (((((188 : K) * p.P) * p.X) * (p.m : K)) * (p.L ^ 5))) + (((((355 : K) * p.P) * (p.L ^ 4)) * (p.X ^ 2)) * ((p.m : K) ^ 3))) + (((((1093 : K) * p.P) * (p.L ^ 4)) * (p.X ^ 2)) * ((p.m : K) ^ 2))) + (((((1200 : K) * p.L) * p.P) * (p.m : K)) * (p.X ^ 5))) + (((((4510 : K) * p.P) * (p.m : K)) * (p.L ^ 2)) * (p.X ^ 4))) = 0 :=
    hs5 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 6 hn1))
  have hs7 : (0 : K) = (2 : K)^1 * (((2 : K) * p.X) + (p.L * (p.m : K))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi8 : (0 : K) = 0 ↔ (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 :=
    hs7 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hs9 : (((-1 : K) * p.L) * (p.m : K)) = (2 : K)^1 * p.X := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi10 : (((-1 : K) * p.L) * (p.m : K)) = 0 ↔ p.X = 0 :=
    hs9 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hg11 : ((1 : K) + (p.m : K)) ≠ 0 := by
    have hp : 0 < ((1 : ℚ) + p.m) := by
      linarith
    exact_mod_cast (show ((1 : ℚ) + p.m) ≠ 0 by linarith)
  have hg12 : p.L ≠ 0 := by
    intro hz
    apply hL
    calc p.L = p.L * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn13 : (((-4 : K) * (p.L ^ 3)) + (((-4 : K) * (p.m : K)) * (p.L ^ 3))) ≠ 0 := by
    have h : (((-4 : K) * ((1 : K) + (p.m : K))^1) * p.L^3) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg11)) (pow_ne_zero 3 hg12))
    convert h using 1 <;> ring
  have eq14 : (((((((8 : K) + ((5 : K) * ((p.m : K) ^ 2))) + ((16 : K) * (p.m : K))) + (((-64 : K) * p.L) * p.P)) + ((((-96 : K) * p.L) * p.P) * (p.m : K))) + ((((96 : K) * p.L) * p.P) * ((p.m : K) ^ 2))) + ((((128 : K) * p.L) * p.P) * ((p.m : K) ^ 3))) = 0 := by
    apply (mul_eq_zero.mp (_ : (((-4 : K) * (p.L ^ 3)) + (((-4 : K) * (p.m : K)) * (p.L ^ 3))) * (((((((8 : K) + ((5 : K) * ((p.m : K) ^ 2))) + ((16 : K) * (p.m : K))) + (((-64 : K) * p.L) * p.P)) + ((((-96 : K) * p.L) * p.P) * (p.m : K))) + ((((96 : K) * p.L) * p.P) * ((p.m : K) ^ 2))) + ((((128 : K) * p.L) * p.P) * ((p.m : K) ^ 3))) = 0)).resolve_left hn13
    linear_combination (hi4.2 fW)
  have hg15 : ((1 : K) + (p.m : K)) ≠ 0 := by
    have hp : 0 < ((1 : ℚ) + p.m) := by
      linarith
    exact_mod_cast (show ((1 : ℚ) + p.m) ≠ 0 by linarith)
  have hg16 : ((2 : K) + ((3 : K) * (p.m : K))) ≠ 0 := by
    have hp : 0 < ((2 : ℚ) + ((3 : ℚ) * p.m)) := by
      linarith
    exact_mod_cast (show ((2 : ℚ) + ((3 : ℚ) * p.m)) ≠ 0 by linarith)
  have hg17 : ((2 : K) + ((5 : K) * (p.m : K))) ≠ 0 := by
    have hp : 0 < ((2 : ℚ) + ((5 : ℚ) * p.m)) := by
      linarith
    exact_mod_cast (show ((2 : ℚ) + ((5 : ℚ) * p.m)) ≠ 0 by linarith)
  have hg18 : p.L ≠ 0 := by
    intro hz
    apply hL
    calc p.L = p.L * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn19 : (((((32 : K) * (p.L ^ 5)) + (((120 : K) * (p.L ^ 5)) * ((p.m : K) ^ 3))) + (((160 : K) * (p.m : K)) * (p.L ^ 5))) + (((248 : K) * (p.L ^ 5)) * ((p.m : K) ^ 2))) ≠ 0 := by
    have h : (((((8 : K) * ((1 : K) + (p.m : K))^1) * ((2 : K) + ((3 : K) * (p.m : K)))^1) * ((2 : K) + ((5 : K) * (p.m : K)))^1) * p.L^5) ≠ 0 := (mul_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg15)) (pow_ne_zero 1 hg16)) (pow_ne_zero 1 hg17)) (pow_ne_zero 5 hg18))
    convert h using 1 <;> ring
  have eq20 : (((((((4 : K) + ((4 : K) * ((p.m : K) ^ 2))) + ((14 : K) * (p.m : K))) + (((-32 : K) * p.L) * p.P)) + ((((-96 : K) * p.L) * p.P) * (p.m : K))) + ((((96 : K) * p.L) * p.P) * ((p.m : K) ^ 2))) + ((((241 : K) * p.L) * p.P) * ((p.m : K) ^ 3))) = 0 := by
    apply (mul_eq_zero.mp (_ : (((((32 : K) * (p.L ^ 5)) + (((120 : K) * (p.L ^ 5)) * ((p.m : K) ^ 3))) + (((160 : K) * (p.m : K)) * (p.L ^ 5))) + (((248 : K) * (p.L ^ 5)) * ((p.m : K) ^ 2))) * (((((((4 : K) + ((4 : K) * ((p.m : K) ^ 2))) + ((14 : K) * (p.m : K))) + (((-32 : K) * p.L) * p.P)) + ((((-96 : K) * p.L) * p.P) * (p.m : K))) + ((((96 : K) * p.L) * p.P) * ((p.m : K) ^ 2))) + ((((241 : K) * p.L) * p.P) * ((p.m : K) ^ 3))) = 0)).resolve_left hn19
    linear_combination (hi6.2 fB)
  have hg21 : ((4 : K) + ((7 : K) * (p.m : K))) ≠ 0 := by
    have hp : 0 < ((4 : ℚ) + ((7 : ℚ) * p.m)) := by
      linarith
    exact_mod_cast (show ((4 : ℚ) + ((7 : ℚ) * p.m)) ≠ 0 by linarith)
  have hg22 : (p.m : K) ≠ 0 := by
    intro hz
    apply (hi10.not.mpr hX)
    calc (((-1 : K) * p.L) * (p.m : K)) = (p.m : K) * ((-1 : K) * p.L) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg23 : (((8 : K) + ((11 : K) * ((p.m : K) ^ 2))) + ((28 : K) * (p.m : K))) ≠ 0 := by
    have hp : 0 < (((8 : ℚ) + ((11 : ℚ) * (p.m ^ 2))) + ((28 : ℚ) * p.m)) := by
      have hs24 : 0 < p.m := by linarith
      calc 0 < (((8 : ℚ) + ((11 : ℚ) * (p.m ^ 2))) + ((28 : ℚ) * p.m)) := by positivity
           _ = _ := by ring
    exact_mod_cast (show (((8 : ℚ) + ((11 : ℚ) * (p.m ^ 2))) + ((28 : ℚ) * p.m)) ≠ 0 by linarith)
  have hn25 : (((((p.m : K) ^ 5) + ((24/11 : K) * ((p.m : K) ^ 3))) + ((32/77 : K) * ((p.m : K) ^ 2))) + ((240/77 : K) * ((p.m : K) ^ 4))) ≠ 0 := by
    have h : ((((1/77 : K) * ((4 : K) + ((7 : K) * (p.m : K)))^1) * (p.m : K)^2) * (((8 : K) + ((11 : K) * ((p.m : K) ^ 2))) + ((28 : K) * (p.m : K)))^1) ≠ 0 := (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg21)) (pow_ne_zero 2 hg22)) (pow_ne_zero 1 hg23))
    convert h using 1 <;> ring
  have ht26 : (((((p.m : K) ^ 5) + ((24/11 : K) * ((p.m : K) ^ 3))) + ((32/77 : K) * ((p.m : K) ^ 2))) + ((240/77 : K) * ((p.m : K) ^ 4))) ^ 1 = 0 := by
    linear_combination (((((-32/693 : K) + ((-32/231 : K) * (p.m : K))) + ((32/231 : K) * ((p.m : K) ^ 2))) + ((241/693 : K) * ((p.m : K) ^ 3)))) * eq14 + (((((64/693 : K) + ((-128/693 : K) * ((p.m : K) ^ 3))) + ((-32/231 : K) * ((p.m : K) ^ 2))) + ((32/231 : K) * (p.m : K)))) * eq20
  exact False.elim (hn25 (pow_eq_zero ht26))

/-- large quadrupole. -/
private theorem leaf2 (p : Point K) (sys : FaceSystem .D p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hL : p.L ≠ 0) (hX : p.X ≠ 0) (hP : p.P ≠ 0) (hCross : (p.m : K)*p.L+2*p.X = 0)
    (c0 : 0 < ((-1 : ℚ) + p.m))
    (c1 : (p.b + ((-1 : ℚ) * p.m)) = 0)
    (c2 : 0 < (p.m + ((-1 : ℚ) * p.q)))
    (c3 : 0 < (((-2 : ℚ) + p.m) + p.q)) : False := by
  have hc : InCell p.m p.b p.q D2Basis := by
    intro v hv
    simp only [D2Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : D2M.value p.env = (p.m : K) := by
    change (p.m : K) = (p.m : K)
    exact_mod_cast (show p.m = p.m by linarith)
  have hbSub : D2B.value p.env = (p.b : K) := by
    change (p.m : K) = (p.b : K)
    exact_mod_cast (show p.m = p.b by linarith)
  have hqSub : D2Q.value p.env = (p.q : K) := by
    change (p.q : K) = (p.q : K)
    exact_mod_cast (show p.q = p.q by linarith)
  have fF := FaceRecord.sound sys hc hmSub hbSub hqSub D2F (by decide +kernel)
  change ((((((((((((((((-3/4 : ℚ) : K) * p.P) * (p.X ^ 3)) + ((p.L * p.P) * (p.X ^ 2))) + (((((-1/8 : ℚ) : K) * p.P) * p.X) * (p.L ^ 2))) + (((((-1/8 : ℚ) : K) * p.P) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((((-1/16 : ℚ) : K) * p.P) * (p.L ^ 3)) * ((p.q : K) ^ 2))) + (((((1/8 : ℚ) : K) * p.P) * (p.m : K)) * (p.L ^ 3))) + (((((1/8 : ℚ) : K) * p.P) * (p.q : K)) * (p.L ^ 3))) + ((((((-9/16 : ℚ) : K) * p.P) * p.X) * (p.q : K)) * (p.L ^ 2))) + ((((((-5/16 : ℚ) : K) * p.P) * p.X) * (p.m : K)) * (p.L ^ 2))) + ((((((-3/16 : ℚ) : K) * p.P) * (p.m : K)) * (p.q : K)) * (p.L ^ 3))) + ((((((1/8 : ℚ) : K) * p.L) * p.P) * (p.q : K)) * (p.X ^ 2))) + ((((((1/8 : ℚ) : K) * p.P) * p.X) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + (((((((1/8 : ℚ) : K) * p.P) * p.X) * (p.m : K)) * (p.q : K)) * (p.L ^ 2))) = 0 at fF
  push_cast at fF
  have hCross0 : (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 := by
    linear_combination hCross
  have hn1 : (2 : K) ≠ 0 := by
    have h : (2 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol2 : p.X = (((-1 : K) * p.L) * (p.m : K)) / (2 : K) := by
    apply (eq_div_iff hn1).2
    linear_combination hCross0
  have hs3 : (((((((((p.P * (p.q : K)) * (p.L ^ 3)) + ((((-1/2 : K) * p.P) * (p.L ^ 3)) * ((p.q : K) ^ 2))) + ((((3/2 : K) * p.P) * (p.m : K)) * (p.L ^ 3))) + ((((3/4 : K) * p.P) * (p.L ^ 3)) * ((p.m : K) ^ 3))) + ((((9/4 : K) * p.P) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((((-1/2 : K) * p.P) * (p.m : K)) * (p.L ^ 3)) * ((p.q : K) ^ 2))) + (((((-1/4 : K) * p.P) * (p.q : K)) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((((3/4 : K) * p.P) * (p.m : K)) * (p.q : K)) * (p.L ^ 3))) = (2 : K)^3 * (((((((((((((((-3/4 : K) * p.P) * (p.X ^ 3)) + ((p.L * p.P) * (p.X ^ 2))) + ((((-1/8 : K) * p.P) * p.X) * (p.L ^ 2))) + ((((-1/8 : K) * p.P) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + ((((-1/16 : K) * p.P) * (p.L ^ 3)) * ((p.q : K) ^ 2))) + ((((1/8 : K) * p.P) * (p.m : K)) * (p.L ^ 3))) + ((((1/8 : K) * p.P) * (p.q : K)) * (p.L ^ 3))) + (((((-9/16 : K) * p.P) * p.X) * (p.q : K)) * (p.L ^ 2))) + (((((-5/16 : K) * p.P) * p.X) * (p.m : K)) * (p.L ^ 2))) + (((((-3/16 : K) * p.P) * (p.m : K)) * (p.q : K)) * (p.L ^ 3))) + (((((1/8 : K) * p.L) * p.P) * (p.q : K)) * (p.X ^ 2))) + (((((1/8 : K) * p.P) * p.X) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + ((((((1/8 : K) * p.P) * p.X) * (p.m : K)) * (p.q : K)) * (p.L ^ 2))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi4 : (((((((((p.P * (p.q : K)) * (p.L ^ 3)) + ((((-1/2 : K) * p.P) * (p.L ^ 3)) * ((p.q : K) ^ 2))) + ((((3/2 : K) * p.P) * (p.m : K)) * (p.L ^ 3))) + ((((3/4 : K) * p.P) * (p.L ^ 3)) * ((p.m : K) ^ 3))) + ((((9/4 : K) * p.P) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((((-1/2 : K) * p.P) * (p.m : K)) * (p.L ^ 3)) * ((p.q : K) ^ 2))) + (((((-1/4 : K) * p.P) * (p.q : K)) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((((3/4 : K) * p.P) * (p.m : K)) * (p.q : K)) * (p.L ^ 3))) = 0 ↔ (((((((((((((((-3/4 : K) * p.P) * (p.X ^ 3)) + ((p.L * p.P) * (p.X ^ 2))) + ((((-1/8 : K) * p.P) * p.X) * (p.L ^ 2))) + ((((-1/8 : K) * p.P) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + ((((-1/16 : K) * p.P) * (p.L ^ 3)) * ((p.q : K) ^ 2))) + ((((1/8 : K) * p.P) * (p.m : K)) * (p.L ^ 3))) + ((((1/8 : K) * p.P) * (p.q : K)) * (p.L ^ 3))) + (((((-9/16 : K) * p.P) * p.X) * (p.q : K)) * (p.L ^ 2))) + (((((-5/16 : K) * p.P) * p.X) * (p.m : K)) * (p.L ^ 2))) + (((((-3/16 : K) * p.P) * (p.m : K)) * (p.q : K)) * (p.L ^ 3))) + (((((1/8 : K) * p.L) * p.P) * (p.q : K)) * (p.X ^ 2))) + (((((1/8 : K) * p.P) * p.X) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + ((((((1/8 : K) * p.P) * p.X) * (p.m : K)) * (p.q : K)) * (p.L ^ 2))) = 0 :=
    hs3 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 3 hn1))
  have hs5 : (0 : K) = (2 : K)^1 * (((2 : K) * p.X) + (p.L * (p.m : K))) := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi6 : (0 : K) = 0 ↔ (((2 : K) * p.X) + (p.L * (p.m : K))) = 0 :=
    hs5 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hs7 : (((-1 : K) * p.L) * (p.m : K)) = (2 : K)^1 * p.X := by
    rw [sol2] <;> field_simp [hn1] <;> ring
  have hi8 : (((-1 : K) * p.L) * (p.m : K)) = 0 ↔ p.X = 0 :=
    hs7 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn1))
  have hg9 : p.P ≠ 0 := by
    intro hz
    apply hP
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg10 : ((1 : K) + (p.m : K)) ≠ 0 := by
    have hp : 0 < ((1 : ℚ) + p.m) := by
      linarith
    exact_mod_cast (show ((1 : ℚ) + p.m) ≠ 0 by linarith)
  have hg11 : p.L ≠ 0 := by
    intro hz
    apply hL
    calc p.L = p.L * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg12 : (((-2 : K) + (p.q : K)) + ((-1 : K) * (p.m : K))) ≠ 0 := by
    have hp : 0 < (((2 : ℚ) + p.m) + ((-1 : ℚ) * p.q)) := by
      linarith
    exact_mod_cast (show (((-2 : ℚ) + p.q) + ((-1 : ℚ) * p.m)) ≠ 0 by linarith)
  have hg13 : (((2 : K) * (p.q : K)) + ((3 : K) * (p.m : K))) ≠ 0 := by
    have hp : 0 < (((2 : ℚ) * p.q) + ((3 : ℚ) * p.m)) := by
      linarith
    exact_mod_cast (show (((2 : ℚ) * p.q) + ((3 : ℚ) * p.m)) ≠ 0 by linarith)
  have hn14 : (((((((((p.P * (p.q : K)) * (p.L ^ 3)) + ((((-1/2 : K) * p.P) * (p.L ^ 3)) * ((p.q : K) ^ 2))) + ((((3/2 : K) * p.P) * (p.m : K)) * (p.L ^ 3))) + ((((3/4 : K) * p.P) * (p.L ^ 3)) * ((p.m : K) ^ 3))) + ((((9/4 : K) * p.P) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((((-1/2 : K) * p.P) * (p.m : K)) * (p.L ^ 3)) * ((p.q : K) ^ 2))) + (((((-1/4 : K) * p.P) * (p.q : K)) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((((3/4 : K) * p.P) * (p.m : K)) * (p.q : K)) * (p.L ^ 3))) ≠ 0 := by
    have h : ((((((-1/4 : K) * p.P^1) * ((1 : K) + (p.m : K))^1) * p.L^3) * (((-2 : K) + (p.q : K)) + ((-1 : K) * (p.m : K)))^1) * (((2 : K) * (p.q : K)) + ((3 : K) * (p.m : K)))^1) ≠ 0 := (mul_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg9)) (pow_ne_zero 1 hg10)) (pow_ne_zero 3 hg11)) (pow_ne_zero 1 hg12)) (pow_ne_zero 1 hg13))
    convert h using 1 <;> ring
  have eq15 : (1 : K) = 0 := by
    apply (mul_eq_zero.mp (_ : (((((((((p.P * (p.q : K)) * (p.L ^ 3)) + ((((-1/2 : K) * p.P) * (p.L ^ 3)) * ((p.q : K) ^ 2))) + ((((3/2 : K) * p.P) * (p.m : K)) * (p.L ^ 3))) + ((((3/4 : K) * p.P) * (p.L ^ 3)) * ((p.m : K) ^ 3))) + ((((9/4 : K) * p.P) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((((-1/2 : K) * p.P) * (p.m : K)) * (p.L ^ 3)) * ((p.q : K) ^ 2))) + (((((-1/4 : K) * p.P) * (p.q : K)) * (p.L ^ 3)) * ((p.m : K) ^ 2))) + (((((3/4 : K) * p.P) * (p.m : K)) * (p.q : K)) * (p.L ^ 3))) * (1 : K) = 0)).resolve_left hn14
    linear_combination (hi4.2 fF)
  have hn16 : (1 : K) ≠ 0 := by
    have h : (1 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have ht17 : (1 : K) ^ 1 = 0 := by
    linear_combination ((1 : K)) * eq15
  exact False.elim (hn16 (pow_eq_zero ht17))

theorem classify (p : Point K) (sys : FaceSystem .D p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hL : p.L ≠ 0) (hX : p.X ≠ 0) (hP : p.P ≠ 0) (hCross : (p.m : K)*p.L+2*p.X = 0)
    (c0 : 0 < ((-1 : ℚ) + p.m)) (c1 : (p.b + ((-1 : ℚ) * p.m)) = 0) (c2 : 0 < (p.m + ((-1 : ℚ) * p.q))) : False := by
  rcases lt_trichotomy (((-2 : ℚ) + p.m) + p.q) 0 with try1 | try1 | try1
  · apply leaf0 p sys hδ hh hL hX hP hCross <;> linarith
  · apply leaf1 p sys hδ hh hL hX hP hCross <;> linarith
  · apply leaf2 p sys hδ hh hL hX hP hCross <;> linarith

end QS.GermPole.CoverD
