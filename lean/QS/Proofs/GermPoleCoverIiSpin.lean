module

public import QS.Proofs.GermPoleResults
public import QS.Data.GermPoleCoverIiSpin
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Generated from cert_iiSpin.json. Face identities, guarded substitutions and
cofactors are checked over the entire rational cell. -/
public section
namespace QS.GermPole.CoverIiSpin
open Data
variable {K : Type*} [Field K] [CharZero K]

set_option maxRecDepth 16384
-- Normalization of the larger polarized faces and their cofactors.
set_option maxHeartbeats 8000000

/-- spin at threshold. -/
private theorem leaf0 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hL : p.L ≠ 0) (hP : p.P ≠ 0) (hII : p.L^2+1 = 0)
    (c0 : p.m = 0)
    (c1 : ((-1 : ℚ) + p.b) = 0)
    (c2 : 0 ≤ ((1 : ℚ) + p.q))
    (c3 : 0 < ((-1 : ℚ) * p.q))
    (c4 : ((1 : ℚ) + p.q) = 0) : False := by
  have hc : InCell p.m p.b p.q iiSpin0Basis := by
    intro v hv
    simp only [iiSpin0Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : iiSpin0SubM.value p.env = (p.m : K) := by
    change ((0 : ℚ) : K) = (p.m : K)
    exact_mod_cast (show (0 : ℚ) = p.m by linarith)
  have hbSub : iiSpin0SubB.value p.env = (p.b : K) := by
    change ((1 : ℚ) : K) = (p.b : K)
    exact_mod_cast (show (1 : ℚ) = p.b by linarith)
  have hqSub : iiSpin0SubQ.value p.env = (p.q : K) := by
    change ((-1 : ℚ) : K) = (p.q : K)
    exact_mod_cast (show (-1 : ℚ) = p.q by linarith)
  have fW := FaceRecord.sound sys hc hmSub hbSub hqSub iiSpin0W (by decide +kernel)
  change (((((((2 : ℚ) : K) * p.P) * (p.L ^ 2)) + ((((5/2 : ℚ) : K) * p.P) * (p.L ^ 4))) + (((((-1 : ℚ) : K) * p.L) * (p.param 0)) * (p.param 6))) + (((((-1 : ℚ) : K) * (p.param 0)) * (p.param 6)) * (p.L ^ 3))) = 0 at fW
  push_cast at fW
  have hg1 : p.L ≠ 0 := by
    intro hz
    apply hL
    calc p.L = p.L * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn2 : ((1/2 : K) * p.L) ≠ 0 := by
    have h : ((1/2 : K) * p.L^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg1))
    convert h using 1 <;> ring
  have eq3 : ((((((-2 : K) * (p.param 0)) * (p.param 6)) + (((4 : K) * p.L) * p.P)) + (((5 : K) * p.P) * (p.L ^ 3))) + ((((-2 : K) * (p.param 0)) * (p.param 6)) * (p.L ^ 2))) = 0 := by
    apply (mul_eq_zero.mp (_ : ((1/2 : K) * p.L) * ((((((-2 : K) * (p.param 0)) * (p.param 6)) + (((4 : K) * p.L) * p.P)) + (((5 : K) * p.P) * (p.L ^ 3))) + ((((-2 : K) * (p.param 0)) * (p.param 6)) * (p.L ^ 2))) = 0)).resolve_left hn2
    linear_combination fW
  have hg4 : p.P ≠ 0 := by
    intro hz
    apply hP
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn5 : p.P ≠ 0 := by
    have h : ((1 : K) * p.P^1) ≠ 0 := (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg4))
    convert h using 1 <;> ring
  have ht6 : p.P ^ 1 = 0 := by
    linear_combination (p.L) * eq3 + (((p.P + (((-5 : K) * p.P) * (p.L ^ 2))) + ((((2 : K) * p.L) * (p.param 0)) * (p.param 6)))) * hII
  exact False.elim (hn5 (eq_zero_of_pow_eq_zero ht6))

/-- shallow spin. -/
private theorem leaf1 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hL : p.L ≠ 0) (hP : p.P ≠ 0) (hII : p.L^2+1 = 0)
    (c0 : p.m = 0)
    (c1 : ((-1 : ℚ) + p.b) = 0)
    (c2 : 0 ≤ ((1 : ℚ) + p.q))
    (c3 : 0 < ((-1 : ℚ) * p.q))
    (c4 : 0 < ((1 : ℚ) + p.q)) : False := by
  have hc : InCell p.m p.b p.q iiSpin1Basis := by
    intro v hv
    simp only [iiSpin1Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : iiSpin1SubM.value p.env = (p.m : K) := by
    change ((0 : ℚ) : K) = (p.m : K)
    exact_mod_cast (show (0 : ℚ) = p.m by linarith)
  have hbSub : iiSpin1SubB.value p.env = (p.b : K) := by
    change ((1 : ℚ) : K) = (p.b : K)
    exact_mod_cast (show (1 : ℚ) = p.b by linarith)
  have hqSub : iiSpin1SubQ.value p.env = (p.q : K) := by
    change (p.q : K) = (p.q : K)
    exact_mod_cast (show p.q = p.q by linarith)
  have fW := FaceRecord.sound sys hc hmSub hbSub hqSub iiSpin1W (by decide +kernel)
  change ((((((((((5/2 : ℚ) : K) * p.P) * (p.L ^ 2)) + ((((5/2 : ℚ) : K) * p.P) * (p.L ^ 4))) + (((((-5/4 : ℚ) : K) * p.P) * (p.q : K)) * (p.L ^ 4))) + (((((-3/2 : ℚ) : K) * p.P) * (p.L ^ 4)) * ((p.q : K) ^ 2))) + (((((-1/4 : ℚ) : K) * p.P) * (p.L ^ 2)) * ((p.q : K) ^ 2))) + (((((-1/4 : ℚ) : K) * p.P) * (p.L ^ 4)) * ((p.q : K) ^ 3))) + (((((1/4 : ℚ) : K) * p.P) * (p.q : K)) * (p.L ^ 2))) = 0 at fW
  push_cast at fW
  have hg1 : p.P ≠ 0 := by
    intro hz
    apply hP
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg2 : p.L ≠ 0 := by
    intro hz
    apply hL
    calc p.L = p.L * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hn3 : (((-1/4 : K) * p.P) * (p.L ^ 2)) ≠ 0 := by
    have h : (((-1/4 : K) * p.P^1) * p.L^2) ≠ 0 := (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg1)) (pow_ne_zero 2 hg2))
    convert h using 1 <;> ring
  have eq4 : (((((((-10 : K) + ((p.q : K) ^ 2)) + ((-1 : K) * (p.q : K))) + ((-10 : K) * (p.L ^ 2))) + ((p.L ^ 2) * ((p.q : K) ^ 3))) + (((5 : K) * (p.q : K)) * (p.L ^ 2))) + (((6 : K) * (p.L ^ 2)) * ((p.q : K) ^ 2))) = 0 := by
    apply (mul_eq_zero.mp (_ : (((-1/4 : K) * p.P) * (p.L ^ 2)) * (((((((-10 : K) + ((p.q : K) ^ 2)) + ((-1 : K) * (p.q : K))) + ((-10 : K) * (p.L ^ 2))) + ((p.L ^ 2) * ((p.q : K) ^ 3))) + (((5 : K) * (p.q : K)) * (p.L ^ 2))) + (((6 : K) * (p.L ^ 2)) * ((p.q : K) ^ 2))) = 0)).resolve_left hn3
    linear_combination fW
  have hg5 : (p.q : K) ≠ 0 := by
    have hp : 0 < ((-1 : ℚ) * p.q) := by
      linarith
    exact_mod_cast (show p.q ≠ 0 by linarith)
  have hg6 : ((2 : K) + (p.q : K)) ≠ 0 := by
    have hp : 0 < ((2 : ℚ) + p.q) := by
      linarith
    exact_mod_cast (show ((2 : ℚ) + p.q) ≠ 0 by linarith)
  have hg7 : ((3 : K) + (p.q : K)) ≠ 0 := by
    have hp : 0 < ((3 : ℚ) + p.q) := by
      linarith
    exact_mod_cast (show ((3 : ℚ) + p.q) ≠ 0 by linarith)
  have hn8 : ((((p.q : K) ^ 3) + ((5 : K) * ((p.q : K) ^ 2))) + ((6 : K) * (p.q : K))) ≠ 0 := by
    have h : ((((1 : K) * (p.q : K)^1) * ((2 : K) + (p.q : K))^1) * ((3 : K) + (p.q : K))^1) ≠ 0 := (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg5)) (pow_ne_zero 1 hg6)) (pow_ne_zero 1 hg7))
    convert h using 1 <;> ring
  have ht9 : ((((p.q : K) ^ 3) + ((5 : K) * ((p.q : K) ^ 2))) + ((6 : K) * (p.q : K))) ^ 1 = 0 := by
    linear_combination ((-1 : K)) * eq4 + (((((-10 : K) + ((p.q : K) ^ 3)) + ((5 : K) * (p.q : K))) + ((6 : K) * ((p.q : K) ^ 2)))) * hII
  exact False.elim (hn8 (eq_zero_of_pow_eq_zero ht9))

theorem classify (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hL : p.L ≠ 0) (hP : p.P ≠ 0) (hII : p.L^2+1 = 0)
    (c0 : p.m = 0) (c1 : ((-1 : ℚ) + p.b) = 0) (c2 : 0 ≤ ((1 : ℚ) + p.q)) (c3 : 0 < ((-1 : ℚ) * p.q)) : False := by
  rcases lt_trichotomy ((1 : ℚ) + p.q) 0 with try1 | try1 | try1
  · exfalso; linarith
  · apply leaf0 p sys hδ hh hL hP hII <;> linarith
  · apply leaf1 p sys hδ hh hL hP hII <;> linarith

end QS.GermPole.CoverIiSpin
