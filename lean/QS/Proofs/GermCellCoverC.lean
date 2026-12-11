module

public import QS.Proofs.GermCellDecision
public import QS.Data.GermCellCoverC
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Generated cell proofs. The coefficient identities and order comparisons
are checked on the full grouped rows by Leaf.check. -/

public section
namespace QS.GermCell.CoverC
open ChartCalc Data
variable {K : Type*} [Field K] [CharZero K]

/-- C, small. -/
private theorem cellC0Result (m : Point K) (sys : FaceSystem .C m) (hL : m.L ≠ 0) (hP : m.P ≠ 0)
    (c0 : 0 < m.b)
    (c1 : 0 < (m.b + ((-1 : ℚ) * m.q)))
    (c2 : 0 < ((2 : ℚ) + ((-1 : ℚ) * m.b) + ((-1 : ℚ) * m.q))) : False := by
  have hc : InCell m.b m.q cellC0Basis := by
    intro a ha
    simp only [cellC0Basis, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl | rfl | rfl <;> norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hb : cellC0.bSub.value m.env = (m.b : K) := by
    change (m.b : K) = (m.b : K)
    exact_mod_cast (show m.b = m.b by linarith)
  have hq : cellC0.qSub.value m.env = (m.q : K) := by
    change (m.q : K) = (m.q : K)
    exact_mod_cast (show m.q = m.q by linarith)
  have H := Leaf.sound sys (d := cellC0) (by decide +kernel) hb hq hc
  have nzguard0 : m.L ≠ 0 := hL
  have nzguard : cellC0.guard.value m.env ≠ 0 := by
    change (((1/64 : ℚ) : K) * (m.L ^ 2)) ≠ 0
    exact (mul_ne_zero (by norm_num) (pow_ne_zero 2 nzguard0))
  have nztarget0 : (m.b : K) ≠ 0 := by exact_mod_cast (show m.b ≠ 0 from ne_of_gt (by linarith))
  have nztarget : cellC0.target.value m.env ≠ 0 := by
    change (((1 : ℚ) : K) * ((m.b : K) ^ 1)) ≠ 0
    exact (mul_ne_zero (by norm_num) (pow_ne_zero 1 nztarget0))
  exact (mul_ne_zero nzguard nztarget) H

/-- C, quadrupole tie. -/
private theorem cellC1Result (m : Point K) (sys : FaceSystem .C m) (hL : m.L ≠ 0) (hP : m.P ≠ 0)
    (c0 : 0 < m.b)
    (c1 : 0 < (m.b + ((-1 : ℚ) * m.q)))
    (c2 : 0 = ((-2 : ℚ) + m.b + m.q)) : False := by
  have hc : InCell m.b m.q cellC1Basis := by
    intro a ha
    simp only [cellC1Basis, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl | rfl | rfl | rfl <;> norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hb : cellC1.bSub.value m.env = (m.b : K) := by
    change (m.b : K) = (m.b : K)
    exact_mod_cast (show m.b = m.b by linarith)
  have hq : cellC1.qSub.value m.env = (m.q : K) := by
    change (((2 : ℚ) : K) + (((-1 : ℚ) : K) * (m.b : K))) = (m.q : K)
    exact_mod_cast (show ((2 : ℚ) + ((-1 : ℚ) * m.b)) = m.q by linarith)
  have H := Leaf.sound sys (d := cellC1) (by decide +kernel) hb hq hc
  have nzguard0 : (m.b : K) ≠ 0 := by exact_mod_cast (show m.b ≠ 0 from ne_of_gt (by linarith))
  have nzguard1 : m.L ≠ 0 := hL
  have nzguard : cellC1.guard.value m.env ≠ 0 := by
    change ((((-1/131072 : ℚ) : K) * ((m.b : K) ^ 1)) * (m.L ^ 5)) ≠ 0
    exact (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 nzguard0)) (pow_ne_zero 5 nzguard1))
  have nztarget0 : (m.b : K) ≠ 0 := by exact_mod_cast (show m.b ≠ 0 from ne_of_gt (by linarith))
  have nztarget1 : (((1 : ℚ) : K) + (m.b : K)) ≠ 0 := by exact_mod_cast (show ((1 : ℚ) + m.b) ≠ 0 from ne_of_gt (by linarith))
  have nztarget2 : (((2 : ℚ) : K) + (m.b : K)) ≠ 0 := by exact_mod_cast (show ((2 : ℚ) + m.b) ≠ 0 from ne_of_gt (by linarith))
  have nztarget : cellC1.target.value m.env ≠ 0 := by
    change (((((2 : ℚ) : K) * ((m.b : K) ^ 1)) * ((((1 : ℚ) : K) + (m.b : K)) ^ 1)) * ((((2 : ℚ) : K) + (m.b : K)) ^ 1)) ≠ 0
    exact (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 nztarget0)) (pow_ne_zero 1 nztarget1)) (pow_ne_zero 1 nztarget2))
  exact (mul_ne_zero nzguard nztarget) H

/-- C, large quadrupole. -/
private theorem cellC2Result (m : Point K) (sys : FaceSystem .C m) (hL : m.L ≠ 0) (hP : m.P ≠ 0)
    (c0 : 0 < m.b)
    (c1 : 0 < (m.b + ((-1 : ℚ) * m.q)))
    (c2 : 0 < ((-2 : ℚ) + m.b + m.q)) : False := by
  have hc : InCell m.b m.q cellC2Basis := by
    intro a ha
    simp only [cellC2Basis, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl | rfl | rfl <;> norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hb : cellC2.bSub.value m.env = (m.b : K) := by
    change (m.b : K) = (m.b : K)
    exact_mod_cast (show m.b = m.b by linarith)
  have hq : cellC2.qSub.value m.env = (m.q : K) := by
    change (m.q : K) = (m.q : K)
    exact_mod_cast (show m.q = m.q by linarith)
  have H := Leaf.sound sys (d := cellC2) (by decide +kernel) hb hq hc
  have nzguard0 : m.P ≠ 0 := hP
  have nzguard1 : m.L ≠ 0 := hL
  have nzguard : cellC2.guard.value m.env ≠ 0 := by
    change ((((-1/16 : ℚ) : K) * (m.P ^ 1)) * (m.L ^ 3)) ≠ 0
    exact (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 nzguard0)) (pow_ne_zero 3 nzguard1))
  have nztarget0 : ((m.b : K) + (m.q : K)) ≠ 0 := by exact_mod_cast (show (m.b + m.q) ≠ 0 from ne_of_gt (by linarith))
  have nztarget1 : (((-2 : ℚ) : K) + (m.q : K) + (((2 : ℚ) : K) * (m.b : K))) ≠ 0 := by exact_mod_cast (show ((-2 : ℚ) + m.q + ((2 : ℚ) * m.b)) ≠ 0 from ne_of_gt (by linarith))
  have nztarget : cellC2.target.value m.env ≠ 0 := by
    change ((((1 : ℚ) : K) * (((m.b : K) + (m.q : K)) ^ 1)) * ((((-2 : ℚ) : K) + (m.q : K) + (((2 : ℚ) : K) * (m.b : K))) ^ 1)) ≠ 0
    exact (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 nztarget0)) (pow_ne_zero 1 nztarget1))
  exact (mul_ne_zero nzguard nztarget) H

theorem classify (m : Point K) (sys : FaceSystem .C m) (hL : m.L ≠ 0) (hP : m.P ≠ 0)
    (u0 : 0 < m.b) (u1 : 0 < (m.b + ((-1 : ℚ) * m.q))) : False := by
  rcases lt_trichotomy ((-2 : ℚ) + m.b + m.q) 0 with s2 | s2 | s2
  · apply cellC0Result m sys hL hP <;> linarith
  · apply cellC1Result m sys hL hP <;> linarith
  · apply cellC2Result m sys hL hP <;> linarith

end QS.GermCell.CoverC
