module

public import QS.Proofs.GermPoleResults
public import QS.Data.GermPoleCoverFast
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Generated from cert_fast.json. Face identities, guarded substitutions and
cofactors are checked over the entire rational cell. -/
public section
namespace QS.GermPole.CoverFast
open Data
variable {K : Type*} [Field K] [CharZero K]

set_option maxRecDepth 16384
-- Normalization of the larger polarized faces and their cofactors.
set_option maxHeartbeats 8000000

/-- derivative dominates. -/
private theorem leaf0 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hL : p.L ≠ 0) (hX : p.X ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : 0 < p.m)
    (c1 : 0 < (p.b + ((-1 : ℚ) * p.m)))
    (c2 : 0 ≤ p.q)
    (c3 : 0 < ((((2 : ℚ) + p.b) + p.m) + ((-1 : ℚ) * p.q))) : False := by
  have hc : InCell p.m p.b p.q fast0Basis := by
    intro v hv
    simp only [fast0Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : fast0SubM.value p.env = (p.m : K) := by
    change (p.m : K) = (p.m : K)
    exact_mod_cast (show p.m = p.m by linarith)
  have hbSub : fast0SubB.value p.env = (p.b : K) := by
    change (p.b : K) = (p.b : K)
    exact_mod_cast (show p.b = p.b by linarith)
  have hqSub : fast0SubQ.value p.env = (p.q : K) := by
    change (p.q : K) = (p.q : K)
    exact_mod_cast (show p.q = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub fast0S (by decide +kernel)
  change (((((1/2 : ℚ) : K) * p.L) * p.X) * (p.m : K)) = 0 at fS
  push_cast at fS
  have hg1 : p.L ≠ 0 := by
    intro hz
    apply hL
    calc p.L = p.L * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg2 : p.X ≠ 0 := by
    intro hz
    apply hX
    calc p.X = p.X * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg3 : (p.m : K) ≠ 0 := by
    have hp : 0 < p.m := by
      linarith
    exact_mod_cast (show p.m ≠ 0 by linarith)
  have hn4 : ((((1/2 : K) * p.L) * p.X) * (p.m : K)) ≠ 0 := by
    have h : ((((1/2 : K) * p.L^1) * p.X^1) * (p.m : K)^1) ≠ 0 := (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg1)) (pow_ne_zero 1 hg2)) (pow_ne_zero 1 hg3))
    convert h using 1 <;> ring
  have eq5 : (1 : K) = 0 := by
    apply (mul_eq_zero.mp (_ : ((((1/2 : K) * p.L) * p.X) * (p.m : K)) * (1 : K) = 0)).resolve_left hn4
    linear_combination fS
  have hn6 : (1 : K) ≠ 0 := by
    have h : (1 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have ht7 : (1 : K) ^ 1 = 0 := by
    linear_combination ((1 : K)) * eq5
  exact False.elim (hn6 (eq_zero_of_pow_eq_zero ht7))

/-- derivative-spin tie. -/
private theorem leaf1 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hL : p.L ≠ 0) (hX : p.X ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : 0 < p.m)
    (c1 : 0 < (p.b + ((-1 : ℚ) * p.m)))
    (c2 : 0 ≤ p.q)
    (c3 : ((((-2 : ℚ) + p.q) + ((-1 : ℚ) * p.b)) + ((-1 : ℚ) * p.m)) = 0) : False := by
  have hc : InCell p.m p.b p.q fast1Basis := by
    intro v hv
    simp only [fast1Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : fast1SubM.value p.env = (p.m : K) := by
    change (p.m : K) = (p.m : K)
    exact_mod_cast (show p.m = p.m by linarith)
  have hbSub : fast1SubB.value p.env = (p.b : K) := by
    change (p.b : K) = (p.b : K)
    exact_mod_cast (show p.b = p.b by linarith)
  have hqSub : fast1SubQ.value p.env = (p.q : K) := by
    change ((((2 : ℚ) : K) + (p.b : K)) + (p.m : K)) = (p.q : K)
    exact_mod_cast (show (((2 : ℚ) + p.b) + p.m) = p.q by linarith)
  have fF := FaceRecord.sound sys hc hmSub hbSub hqSub fast1F (by decide +kernel)
  change (((((((((-1/16 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 2)) + (((((-3/32 : ℚ) : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 2))) + (((((-3/64 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.b : K) ^ 2))) + (((((-1/8 : ℚ) : K) * (p.b : K)) * (p.L ^ 2)) * (p.P ^ 2))) + (((((-1/32 : ℚ) : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + ((((((-5/64 : ℚ) : K) * (p.b : K)) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 2))) = 0 at fF
  push_cast at fF
  have hP0 : p.P ≠ 0 := hP (by linarith)
  have hg1 : p.L ≠ 0 := by
    intro hz
    apply hL
    calc p.L = p.L * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg2 : p.P ≠ 0 := by
    intro hz
    apply hP0
    calc p.P = p.P * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg3 : (((2 : K) + (p.b : K)) + (p.m : K)) ≠ 0 := by
    have hp : 0 < (((2 : ℚ) + p.b) + p.m) := by
      linarith
    exact_mod_cast (show (((2 : ℚ) + p.b) + p.m) ≠ 0 by linarith)
  have hg4 : (((2 : K) + ((2 : K) * (p.m : K))) + ((3 : K) * (p.b : K))) ≠ 0 := by
    have hp : 0 < (((2 : ℚ) + ((2 : ℚ) * p.m)) + ((3 : ℚ) * p.b)) := by
      linarith
    exact_mod_cast (show (((2 : ℚ) + ((2 : ℚ) * p.m)) + ((3 : ℚ) * p.b)) ≠ 0 by linarith)
  have hn5 : ((((((((-1/16 : K) * (p.L ^ 2)) * (p.P ^ 2)) + ((((-3/32 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 2))) + ((((-3/64 : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.b : K) ^ 2))) + ((((-1/8 : K) * (p.b : K)) * (p.L ^ 2)) * (p.P ^ 2))) + ((((-1/32 : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + (((((-5/64 : K) * (p.b : K)) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 2))) ≠ 0 := by
    have h : (((((-1/64 : K) * p.L^2) * p.P^2) * (((2 : K) + (p.b : K)) + (p.m : K))^1) * (((2 : K) + ((2 : K) * (p.m : K))) + ((3 : K) * (p.b : K)))^1) ≠ 0 := (mul_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 2 hg1)) (pow_ne_zero 2 hg2)) (pow_ne_zero 1 hg3)) (pow_ne_zero 1 hg4))
    convert h using 1 <;> ring
  have eq6 : (1 : K) = 0 := by
    apply (mul_eq_zero.mp (_ : ((((((((-1/16 : K) * (p.L ^ 2)) * (p.P ^ 2)) + ((((-3/32 : K) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 2))) + ((((-3/64 : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.b : K) ^ 2))) + ((((-1/8 : K) * (p.b : K)) * (p.L ^ 2)) * (p.P ^ 2))) + ((((-1/32 : K) * (p.L ^ 2)) * (p.P ^ 2)) * ((p.m : K) ^ 2))) + (((((-5/64 : K) * (p.b : K)) * (p.m : K)) * (p.L ^ 2)) * (p.P ^ 2))) * (1 : K) = 0)).resolve_left hn5
    linear_combination fF
  have hn7 : (1 : K) ≠ 0 := by
    have h : (1 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have ht8 : (1 : K) ^ 1 = 0 := by
    linear_combination ((1 : K)) * eq6
  exact False.elim (hn7 (eq_zero_of_pow_eq_zero ht8))

/-- spin dominates. -/
private theorem leaf2 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hL : p.L ≠ 0) (hX : p.X ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : 0 < p.m)
    (c1 : 0 < (p.b + ((-1 : ℚ) * p.m)))
    (c2 : 0 ≤ p.q)
    (c3 : 0 < ((((-2 : ℚ) + p.q) + ((-1 : ℚ) * p.b)) + ((-1 : ℚ) * p.m))) : False := by
  have hc : InCell p.m p.b p.q fast2Basis := by
    intro v hv
    simp only [fast2Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : fast2SubM.value p.env = (p.m : K) := by
    change (p.m : K) = (p.m : K)
    exact_mod_cast (show p.m = p.m by linarith)
  have hbSub : fast2SubB.value p.env = (p.b : K) := by
    change (p.b : K) = (p.b : K)
    exact_mod_cast (show p.b = p.b by linarith)
  have hqSub : fast2SubQ.value p.env = (p.q : K) := by
    change (p.q : K) = (p.q : K)
    exact_mod_cast (show p.q = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub fast2S (by decide +kernel)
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
  exact False.elim (hn5 (eq_zero_of_pow_eq_zero ht6))

theorem classify (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hL : p.L ≠ 0) (hX : p.X ≠ 0) (hP : 0 < p.q → p.P ≠ 0)
    (c0 : 0 < p.m) (c1 : 0 < (p.b + ((-1 : ℚ) * p.m))) (c2 : 0 ≤ p.q) : False := by
  rcases lt_trichotomy ((((-2 : ℚ) + p.q) + ((-1 : ℚ) * p.b)) + ((-1 : ℚ) * p.m)) 0 with try1 | try1 | try1
  · apply leaf0 p sys hδ hh hL hX hP <;> linarith
  · apply leaf1 p sys hδ hh hL hX hP <;> linarith
  · apply leaf2 p sys hδ hh hL hX hP <;> linarith

end QS.GermPole.CoverFast
