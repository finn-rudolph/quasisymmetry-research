module

public import QS.Proofs.GermCellDecision
public import QS.Data.GermCellCoverZ
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Generated cell proofs. The coefficient identities and order comparisons
are checked on the full grouped rows by Leaf.check. -/

public section
namespace QS.GermCell.CoverZ
open ChartCalc Data
variable {K : Type*} [Field K] [CharZero K]

/-- Z, small. -/
private theorem cellZ0Result (m : Point K) (sys : FaceSystem .Z m) (hL : m.L ≠ 0) (hP : 0 < m.q → m.P ≠ 0) (hδ : m.param 0 ≠ 0)
    (c0 : 0 < m.b)
    (c1 : 0 ≤ m.q)
    (c2 : 0 < (m.b + ((-1 : ℚ) * m.q)))
    (c3 : 0 < ((1 : ℚ) + ((-1 : ℚ) * m.b))) : False := by
  have hc : InCell m.b m.q cellZ0Basis := by
    intro a ha
    simp only [cellZ0Basis, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl | rfl | rfl | rfl <;> norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hb : cellZ0.bSub.value m.env = (m.b : K) := by
    change (m.b : K) = (m.b : K)
    exact_mod_cast (show m.b = m.b by linarith)
  have hq : cellZ0.qSub.value m.env = (m.q : K) := by
    change (m.q : K) = (m.q : K)
    exact_mod_cast (show m.q = m.q by linarith)
  have H := Leaf.sound sys (d := cellZ0) (by decide +kernel) hb hq hc
  have nzguard0 : m.L ≠ 0 := hL
  have nzguard : cellZ0.guard.value m.env ≠ 0 := by
    change (((1/64 : ℚ) : K) * (m.L ^ 2)) ≠ 0
    exact (mul_ne_zero (by norm_num) (pow_ne_zero 2 nzguard0))
  have nztarget0 : (m.b : K) ≠ 0 := by exact_mod_cast (show m.b ≠ 0 from ne_of_gt (by linarith))
  have nztarget : cellZ0.target.value m.env ≠ 0 := by
    change (((1 : ℚ) : K) * ((m.b : K) ^ 1)) ≠ 0
    exact (mul_ne_zero (by norm_num) (pow_ne_zero 1 nztarget0))
  exact (mul_ne_zero nzguard nztarget) H

/-- Z, cell ii. -/
private theorem cellZ1Result (m : Point K) (sys : FaceSystem .Z m) (hL : m.L ≠ 0) (hP : 0 < m.q → m.P ≠ 0) (hδ : m.param 0 ≠ 0)
    (c0 : 0 < m.b)
    (c1 : 0 ≤ m.q)
    (c2 : 0 < (m.b + ((-1 : ℚ) * m.q)))
    (c3 : 0 = ((-1 : ℚ) + m.b))
    (c4 : 0 = m.q) : (m.b = 1 ∧ m.q = 0 ∧ m.L^2 + 1 = 0) ∨ (m.b = m.q ∧ (m.L-m.P)*(m.L+m.P) = 0) := by
  have hc : InCell m.b m.q cellZ1Basis := by
    intro a ha
    simp only [cellZ1Basis, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hb : cellZ1.bSub.value m.env = (m.b : K) := by
    change ((1 : ℚ) : K) = (m.b : K)
    exact_mod_cast (show (1 : ℚ) = m.b by linarith)
  have hq : cellZ1.qSub.value m.env = (m.q : K) := by
    change ((0 : ℚ) : K) = (m.q : K)
    exact_mod_cast (show (0 : ℚ) = m.q by linarith)
  have H := Leaf.sound sys (d := cellZ1) (by decide +kernel) hb hq hc
  have nzguard0 : m.L ≠ 0 := hL
  have nzguard : cellZ1.guard.value m.env ≠ 0 := by
    change (((1/64 : ℚ) : K) * (m.L ^ 2)) ≠ 0
    exact (mul_ne_zero (by norm_num) (pow_ne_zero 2 nzguard0))
  left
  refine ⟨by linarith, by linarith, ?_⟩
  have ht := (mul_eq_zero.mp H).resolve_left nzguard
  change (((1 : ℚ) : K) + (m.L ^ 2)) = 0 at ht
  push_cast at ht
  linear_combination ht

/-- Z, polar spin below the tie. -/
private theorem cellZ2Result (m : Point K) (sys : FaceSystem .Z m) (hL : m.L ≠ 0) (hP : 0 < m.q → m.P ≠ 0) (hδ : m.param 0 ≠ 0)
    (c0 : 0 < m.b)
    (c1 : 0 ≤ m.q)
    (c2 : 0 < (m.b + ((-1 : ℚ) * m.q)))
    (c3 : 0 = ((-1 : ℚ) + m.b))
    (c4 : 0 < m.q) : False := by
  have hc : InCell m.b m.q cellZ2Basis := by
    intro a ha
    simp only [cellZ2Basis, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hb : cellZ2.bSub.value m.env = (m.b : K) := by
    change ((1 : ℚ) : K) = (m.b : K)
    exact_mod_cast (show (1 : ℚ) = m.b by linarith)
  have hq : cellZ2.qSub.value m.env = (m.q : K) := by
    change (m.q : K) = (m.q : K)
    exact_mod_cast (show m.q = m.q by linarith)
  have H := Leaf.sound sys (d := cellZ2) (by decide +kernel) hb hq hc
  have nzguard0 : m.P ≠ 0 := hP (by linarith)
  have nzguard1 : m.L ≠ 0 := hL
  have nzguard : cellZ2.guard.value m.env ≠ 0 := by
    change ((((-1/131072 : ℚ) : K) * (m.P ^ 1)) * (m.L ^ 4)) ≠ 0
    exact (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 nzguard0)) (pow_ne_zero 4 nzguard1))
  have nztarget0 : (m.q : K) ≠ 0 := by exact_mod_cast (show m.q ≠ 0 from ne_of_gt (by linarith))
  have nztarget1 : (((2 : ℚ) : K) + (m.q : K)) ≠ 0 := by exact_mod_cast (show ((2 : ℚ) + m.q) ≠ 0 from ne_of_gt (by linarith))
  have nztarget2 : (((3 : ℚ) : K) + (m.q : K)) ≠ 0 := by exact_mod_cast (show ((3 : ℚ) + m.q) ≠ 0 from ne_of_gt (by linarith))
  have nztarget : cellZ2.target.value m.env ≠ 0 := by
    change (((((1 : ℚ) : K) * ((m.q : K) ^ 1)) * ((((2 : ℚ) : K) + (m.q : K)) ^ 1)) * ((((3 : ℚ) : K) + (m.q : K)) ^ 1)) ≠ 0
    exact (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 nztarget0)) (pow_ne_zero 1 nztarget1)) (pow_ne_zero 1 nztarget2))
  exact (mul_ne_zero nzguard nztarget) H

/-- Z, large ell. -/
private theorem cellZ3Result (m : Point K) (sys : FaceSystem .Z m) (hL : m.L ≠ 0) (hP : 0 < m.q → m.P ≠ 0) (hδ : m.param 0 ≠ 0)
    (c0 : 0 < m.b)
    (c1 : 0 ≤ m.q)
    (c2 : 0 < (m.b + ((-1 : ℚ) * m.q)))
    (c3 : 0 < ((-1 : ℚ) + m.b)) : False := by
  have hc : InCell m.b m.q cellZ3Basis := by
    intro a ha
    simp only [cellZ3Basis, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl | rfl | rfl | rfl <;> norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hb : cellZ3.bSub.value m.env = (m.b : K) := by
    change (m.b : K) = (m.b : K)
    exact_mod_cast (show m.b = m.b by linarith)
  have hq : cellZ3.qSub.value m.env = (m.q : K) := by
    change (m.q : K) = (m.q : K)
    exact_mod_cast (show m.q = m.q by linarith)
  have H := Leaf.sound sys (d := cellZ3) (by decide +kernel) hb hq hc
  have nzguard0 : m.L ≠ 0 := hL
  have nzguard : cellZ3.guard.value m.env ≠ 0 := by
    change (((1/64 : ℚ) : K) * (m.L ^ 4)) ≠ 0
    exact (mul_ne_zero (by norm_num) (pow_ne_zero 4 nzguard0))
  have nztarget0 : (m.b : K) ≠ 0 := by exact_mod_cast (show m.b ≠ 0 from ne_of_gt (by linarith))
  have nztarget1 : (((-2 : ℚ) : K) + (((3 : ℚ) : K) * (m.b : K))) ≠ 0 := by exact_mod_cast (show ((-2 : ℚ) + ((3 : ℚ) * m.b)) ≠ 0 from ne_of_gt (by linarith))
  have nztarget : cellZ3.target.value m.env ≠ 0 := by
    change ((((1 : ℚ) : K) * ((m.b : K) ^ 1)) * ((((-2 : ℚ) : K) + (((3 : ℚ) : K) * (m.b : K))) ^ 1)) ≠ 0
    exact (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 nztarget0)) (pow_ne_zero 1 nztarget1))
  exact (mul_ne_zero nzguard nztarget) H

/-- Z, small. -/
private theorem cellZ4Result (m : Point K) (sys : FaceSystem .Z m) (hL : m.L ≠ 0) (hP : 0 < m.q → m.P ≠ 0) (hδ : m.param 0 ≠ 0)
    (c0 : 0 < m.b)
    (c1 : 0 ≤ m.q)
    (c2 : 0 = (m.q + ((-1 : ℚ) * m.b)))
    (c3 : 0 < ((1 : ℚ) + ((-1 : ℚ) * m.b))) : False := by
  have hc : InCell m.b m.q cellZ4Basis := by
    intro a ha
    simp only [cellZ4Basis, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hb : cellZ4.bSub.value m.env = (m.b : K) := by
    change (m.b : K) = (m.b : K)
    exact_mod_cast (show m.b = m.b by linarith)
  have hq : cellZ4.qSub.value m.env = (m.q : K) := by
    change (m.b : K) = (m.q : K)
    exact_mod_cast (show m.b = m.q by linarith)
  have H := Leaf.sound sys (d := cellZ4) (by decide +kernel) hb hq hc
  have nzguard0 : m.L ≠ 0 := hL
  have nzguard : cellZ4.guard.value m.env ≠ 0 := by
    change (((1/64 : ℚ) : K) * (m.L ^ 2)) ≠ 0
    exact (mul_ne_zero (by norm_num) (pow_ne_zero 2 nzguard0))
  have nztarget0 : (m.b : K) ≠ 0 := by exact_mod_cast (show m.b ≠ 0 from ne_of_gt (by linarith))
  have nztarget : cellZ4.target.value m.env ≠ 0 := by
    change (((1 : ℚ) : K) * ((m.b : K) ^ 1)) ≠ 0
    exact (mul_ne_zero (by norm_num) (pow_ne_zero 1 nztarget0))
  exact (mul_ne_zero nzguard nztarget) H

/-- Z, double tie. -/
private theorem cellZ5Result (m : Point K) (sys : FaceSystem .Z m) (hL : m.L ≠ 0) (hP : 0 < m.q → m.P ≠ 0) (hδ : m.param 0 ≠ 0)
    (c0 : 0 < m.b)
    (c1 : 0 ≤ m.q)
    (c2 : 0 = (m.q + ((-1 : ℚ) * m.b)))
    (c3 : 0 = ((-1 : ℚ) + m.b)) : False := by
  have hc : InCell m.b m.q cellZ5Basis := by
    intro a ha
    simp only [cellZ5Basis, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hb : cellZ5.bSub.value m.env = (m.b : K) := by
    change ((1 : ℚ) : K) = (m.b : K)
    exact_mod_cast (show (1 : ℚ) = m.b by linarith)
  have hq : cellZ5.qSub.value m.env = (m.q : K) := by
    change ((1 : ℚ) : K) = (m.q : K)
    exact_mod_cast (show (1 : ℚ) = m.q by linarith)
  have H := Leaf.sound sys (d := cellZ5) (by decide +kernel) hb hq hc
  have nzguard0 : m.P ≠ 0 := hP (by linarith)
  have nzguard1 : m.L ≠ 0 := hL
  have nzguard : cellZ5.guard.value m.env ≠ 0 := by
    change ((((-1/131072 : ℚ) : K) * (m.P ^ 1)) * (m.L ^ 4)) ≠ 0
    exact (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 nzguard0)) (pow_ne_zero 4 nzguard1))
  have nztarget : cellZ5.target.value m.env ≠ 0 := by
    change ((12 : ℚ) : K) ≠ 0
    exact (by norm_num)
  exact (mul_ne_zero nzguard nztarget) H

/-- Z, transfer. -/
private theorem cellZ6Result (m : Point K) (sys : FaceSystem .Z m) (hL : m.L ≠ 0) (hP : 0 < m.q → m.P ≠ 0) (hδ : m.param 0 ≠ 0)
    (c0 : 0 < m.b)
    (c1 : 0 ≤ m.q)
    (c2 : 0 = (m.q + ((-1 : ℚ) * m.b)))
    (c3 : 0 < ((-1 : ℚ) + m.b)) : (m.b = 1 ∧ m.q = 0 ∧ m.L^2 + 1 = 0) ∨ (m.b = m.q ∧ (m.L-m.P)*(m.L+m.P) = 0) := by
  have hc : InCell m.b m.q cellZ6Basis := by
    intro a ha
    simp only [cellZ6Basis, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hb : cellZ6.bSub.value m.env = (m.b : K) := by
    change (m.b : K) = (m.b : K)
    exact_mod_cast (show m.b = m.b by linarith)
  have hq : cellZ6.qSub.value m.env = (m.q : K) := by
    change (m.b : K) = (m.q : K)
    exact_mod_cast (show m.b = m.q by linarith)
  have H := Leaf.sound sys (d := cellZ6) (by decide +kernel) hb hq hc
  have nzguard0 : (m.b : K) ≠ 0 := by exact_mod_cast (show m.b ≠ 0 from ne_of_gt (by linarith))
  have nzguard1 : (((-2 : ℚ) : K) + (((3 : ℚ) : K) * (m.b : K))) ≠ 0 := by exact_mod_cast (show ((-2 : ℚ) + ((3 : ℚ) * m.b)) ≠ 0 from ne_of_gt (by linarith))
  have nzguard2 : m.L ≠ 0 := hL
  have nzguard : cellZ6.guard.value m.env ≠ 0 := by
    change (((((1/64 : ℚ) : K) * ((m.b : K) ^ 1)) * ((((-2 : ℚ) : K) + (((3 : ℚ) : K) * (m.b : K))) ^ 1)) * (m.L ^ 2)) ≠ 0
    exact (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 nzguard0)) (pow_ne_zero 1 nzguard1)) (pow_ne_zero 2 nzguard2))
  right
  refine ⟨by linarith, ?_⟩
  have ht := (mul_eq_zero.mp H).resolve_left nzguard
  change ((m.L + m.P) * (m.L + (((-1 : ℚ) : K) * m.P))) = 0 at ht
  push_cast at ht
  linear_combination ht

/-- Z, small. -/
private theorem cellZ7Result (m : Point K) (sys : FaceSystem .Z m) (hL : m.L ≠ 0) (hP : 0 < m.q → m.P ≠ 0) (hδ : m.param 0 ≠ 0)
    (c0 : 0 < m.b)
    (c1 : 0 ≤ m.q)
    (c2 : 0 < (m.q + ((-1 : ℚ) * m.b)))
    (c3 : 0 < ((1 : ℚ) + ((-1 : ℚ) * m.q))) : False := by
  have hc : InCell m.b m.q cellZ7Basis := by
    intro a ha
    simp only [cellZ7Basis, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl | rfl | rfl | rfl <;> norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hb : cellZ7.bSub.value m.env = (m.b : K) := by
    change (m.b : K) = (m.b : K)
    exact_mod_cast (show m.b = m.b by linarith)
  have hq : cellZ7.qSub.value m.env = (m.q : K) := by
    change (m.q : K) = (m.q : K)
    exact_mod_cast (show m.q = m.q by linarith)
  have H := Leaf.sound sys (d := cellZ7) (by decide +kernel) hb hq hc
  have nzguard0 : m.L ≠ 0 := hL
  have nzguard : cellZ7.guard.value m.env ≠ 0 := by
    change (((1/64 : ℚ) : K) * (m.L ^ 2)) ≠ 0
    exact (mul_ne_zero (by norm_num) (pow_ne_zero 2 nzguard0))
  have nztarget0 : (m.b : K) ≠ 0 := by exact_mod_cast (show m.b ≠ 0 from ne_of_gt (by linarith))
  have nztarget : cellZ7.target.value m.env ≠ 0 := by
    change (((1 : ℚ) : K) * ((m.b : K) ^ 1)) ≠ 0
    exact (mul_ne_zero (by norm_num) (pow_ne_zero 1 nztarget0))
  exact (mul_ne_zero nzguard nztarget) H

/-- Z, unit spin exponent. -/
private theorem cellZ8Result (m : Point K) (sys : FaceSystem .Z m) (hL : m.L ≠ 0) (hP : 0 < m.q → m.P ≠ 0) (hδ : m.param 0 ≠ 0)
    (c0 : 0 < m.b)
    (c1 : 0 ≤ m.q)
    (c2 : 0 < (m.q + ((-1 : ℚ) * m.b)))
    (c3 : 0 = ((-1 : ℚ) + m.q)) : False := by
  have hc : InCell m.b m.q cellZ8Basis := by
    intro a ha
    simp only [cellZ8Basis, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hb : cellZ8.bSub.value m.env = (m.b : K) := by
    change (m.b : K) = (m.b : K)
    exact_mod_cast (show m.b = m.b by linarith)
  have hq : cellZ8.qSub.value m.env = (m.q : K) := by
    change ((1 : ℚ) : K) = (m.q : K)
    exact_mod_cast (show (1 : ℚ) = m.q by linarith)
  have H := Leaf.sound sys (d := cellZ8) (by decide +kernel) hb hq hc
  have nzguard0 : m.P ≠ 0 := hP (by linarith)
  have nzguard1 : (m.b : K) ≠ 0 := by exact_mod_cast (show m.b ≠ 0 from ne_of_gt (by linarith))
  have nzguard2 : m.L ≠ 0 := hL
  have nzguard : cellZ8.guard.value m.env ≠ 0 := by
    change (((((-1/131072 : ℚ) : K) * (m.P ^ 1)) * ((m.b : K) ^ 1)) * (m.L ^ 4)) ≠ 0
    exact (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 nzguard0)) (pow_ne_zero 1 nzguard1)) (pow_ne_zero 4 nzguard2))
  have nztarget0 : (((3 : ℚ) : K) + (m.b : K)) ≠ 0 := by exact_mod_cast (show ((3 : ℚ) + m.b) ≠ 0 from ne_of_gt (by linarith))
  have nztarget : cellZ8.target.value m.env ≠ 0 := by
    change (((3 : ℚ) : K) * ((((3 : ℚ) : K) + (m.b : K)) ^ 1)) ≠ 0
    exact (mul_ne_zero (by norm_num) (pow_ne_zero 1 nztarget0))
  exact (mul_ne_zero nzguard nztarget) H

/-- Z, large spin. -/
private theorem cellZ9Result (m : Point K) (sys : FaceSystem .Z m) (hL : m.L ≠ 0) (hP : 0 < m.q → m.P ≠ 0) (hδ : m.param 0 ≠ 0)
    (c0 : 0 < m.b)
    (c1 : 0 ≤ m.q)
    (c2 : 0 < (m.q + ((-1 : ℚ) * m.b)))
    (c3 : 0 < ((-1 : ℚ) + m.q))
    (c4 : 0 < ((2 : ℚ) + m.b + ((-1 : ℚ) * m.q))) : False := by
  have hc : InCell m.b m.q cellZ9Basis := by
    intro a ha
    simp only [cellZ9Basis, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hb : cellZ9.bSub.value m.env = (m.b : K) := by
    change (m.b : K) = (m.b : K)
    exact_mod_cast (show m.b = m.b by linarith)
  have hq : cellZ9.qSub.value m.env = (m.q : K) := by
    change (m.q : K) = (m.q : K)
    exact_mod_cast (show m.q = m.q by linarith)
  have H := Leaf.sound sys (d := cellZ9) (by decide +kernel) hb hq hc
  have nzguard0 : m.L ≠ 0 := hL
  have nzguard1 : m.P ≠ 0 := hP (by linarith)
  have nzguard : cellZ9.guard.value m.env ≠ 0 := by
    change ((((-1/64 : ℚ) : K) * (m.L ^ 2)) * (m.P ^ 2)) ≠ 0
    exact (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 2 nzguard0)) (pow_ne_zero 2 nzguard1))
  have nztarget0 : (m.q : K) ≠ 0 := by exact_mod_cast (show m.q ≠ 0 from ne_of_gt (by linarith))
  have nztarget1 : (((-2 : ℚ) : K) + (m.b : K) + (((2 : ℚ) : K) * (m.q : K))) ≠ 0 := by exact_mod_cast (show ((-2 : ℚ) + m.b + ((2 : ℚ) * m.q)) ≠ 0 from ne_of_gt (by linarith))
  have nztarget : cellZ9.target.value m.env ≠ 0 := by
    change ((((1 : ℚ) : K) * ((m.q : K) ^ 1)) * ((((-2 : ℚ) : K) + (m.b : K) + (((2 : ℚ) : K) * (m.q : K))) ^ 1)) ≠ 0
    exact (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 nztarget0)) (pow_ne_zero 1 nztarget1))
  exact (mul_ne_zero nzguard nztarget) H

/-- Z, slope tie. -/
private theorem cellZ10Result (m : Point K) (sys : FaceSystem .Z m) (hL : m.L ≠ 0) (hP : 0 < m.q → m.P ≠ 0) (hδ : m.param 0 ≠ 0)
    (c0 : 0 < m.b)
    (c1 : 0 ≤ m.q)
    (c2 : 0 < (m.q + ((-1 : ℚ) * m.b)))
    (c3 : 0 < ((-1 : ℚ) + m.q))
    (c4 : 0 = ((-2 : ℚ) + m.q + ((-1 : ℚ) * m.b))) : False := by
  have hc : InCell m.b m.q cellZ10Basis := by
    intro a ha
    simp only [cellZ10Basis, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hb : cellZ10.bSub.value m.env = (m.b : K) := by
    change (m.b : K) = (m.b : K)
    exact_mod_cast (show m.b = m.b by linarith)
  have hq : cellZ10.qSub.value m.env = (m.q : K) := by
    change (((2 : ℚ) : K) + (m.b : K)) = (m.q : K)
    exact_mod_cast (show ((2 : ℚ) + m.b) = m.q by linarith)
  have H := Leaf.sound sys (d := cellZ10) (by decide +kernel) hb hq hc
  have nzguard0 : m.P ≠ 0 := hP (by linarith)
  have nzguard1 : (m.param 0) ≠ 0 := hδ
  have nzguard : cellZ10.guard.value m.env ≠ 0 := by
    change ((((1/2 : ℚ) : K) * (m.P ^ 1)) * ((m.param 0) ^ 1)) ≠ 0
    exact (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 nzguard0)) (pow_ne_zero 1 nzguard1))
  have nztarget : cellZ10.target.value m.env ≠ 0 := by
    change ((1 : ℚ) : K) ≠ 0
    exact (by norm_num)
  exact (mul_ne_zero nzguard nztarget) H

/-- Z, slope strict. -/
private theorem cellZ11Result (m : Point K) (sys : FaceSystem .Z m) (hL : m.L ≠ 0) (hP : 0 < m.q → m.P ≠ 0) (hδ : m.param 0 ≠ 0)
    (c0 : 0 < m.b)
    (c1 : 0 ≤ m.q)
    (c2 : 0 < (m.q + ((-1 : ℚ) * m.b)))
    (c3 : 0 < ((-1 : ℚ) + m.q))
    (c4 : 0 < ((-2 : ℚ) + m.q + ((-1 : ℚ) * m.b))) : False := by
  have hc : InCell m.b m.q cellZ11Basis := by
    intro a ha
    simp only [cellZ11Basis, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hb : cellZ11.bSub.value m.env = (m.b : K) := by
    change (m.b : K) = (m.b : K)
    exact_mod_cast (show m.b = m.b by linarith)
  have hq : cellZ11.qSub.value m.env = (m.q : K) := by
    change (m.q : K) = (m.q : K)
    exact_mod_cast (show m.q = m.q by linarith)
  have H := Leaf.sound sys (d := cellZ11) (by decide +kernel) hb hq hc
  have nzguard0 : m.P ≠ 0 := hP (by linarith)
  have nzguard1 : (m.param 0) ≠ 0 := hδ
  have nzguard : cellZ11.guard.value m.env ≠ 0 := by
    change ((((1/2 : ℚ) : K) * (m.P ^ 1)) * ((m.param 0) ^ 1)) ≠ 0
    exact (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 nzguard0)) (pow_ne_zero 1 nzguard1))
  have nztarget : cellZ11.target.value m.env ≠ 0 := by
    change ((1 : ℚ) : K) ≠ 0
    exact (by norm_num)
  exact (mul_ne_zero nzguard nztarget) H

theorem classify (m : Point K) (sys : FaceSystem .Z m) (hL : m.L ≠ 0) (hP : 0 < m.q → m.P ≠ 0) (hδ : m.param 0 ≠ 0)
    (u0 : 0 < m.b) (u1 : 0 ≤ m.q) : (m.b = 1 ∧ m.q = 0 ∧ m.L^2 + 1 = 0) ∨ (m.b = m.q ∧ (m.L-m.P)*(m.L+m.P) = 0) := by
  rcases lt_trichotomy (m.q + ((-1 : ℚ) * m.b)) 0 with s2 | s2 | s2
  · rcases lt_trichotomy ((-1 : ℚ) + m.b) 0 with s4 | s4 | s4
    · exfalso
      apply cellZ0Result m sys hL hP hδ <;> linarith
    · rcases lt_trichotomy m.q 0 with s6 | s6 | s6
      · exfalso
        linarith
      · apply cellZ1Result m sys hL hP hδ <;> linarith
      · exfalso
        apply cellZ2Result m sys hL hP hδ <;> linarith
    · exfalso
      apply cellZ3Result m sys hL hP hδ <;> linarith
  · rcases lt_trichotomy ((-1 : ℚ) + m.b) 0 with s4 | s4 | s4
    · exfalso
      apply cellZ4Result m sys hL hP hδ <;> linarith
    · exfalso
      apply cellZ5Result m sys hL hP hδ <;> linarith
    · apply cellZ6Result m sys hL hP hδ <;> linarith
  · rcases lt_trichotomy ((-1 : ℚ) + m.q) 0 with s4 | s4 | s4
    · exfalso
      apply cellZ7Result m sys hL hP hδ <;> linarith
    · exfalso
      apply cellZ8Result m sys hL hP hδ <;> linarith
    · rcases lt_trichotomy ((-2 : ℚ) + m.q + ((-1 : ℚ) * m.b)) 0 with s6 | s6 | s6
      · exfalso
        apply cellZ9Result m sys hL hP hδ <;> linarith
      · exfalso
        apply cellZ10Result m sys hL hP hδ <;> linarith
      · exfalso
        apply cellZ11Result m sys hL hP hδ <;> linarith

end QS.GermCell.CoverZ
