module

public import QS.Proofs.GermCellDecision
public import QS.Data.GermCellCoverD
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Generated cell proofs. The coefficient identities and order comparisons
are checked on the full grouped rows by Leaf.check. -/

public section
namespace QS.GermCell.CoverD
open ChartCalc Data
variable {K : Type*} [Field K] [CharZero K]

/-- D, small. -/
private theorem cellD0Result (m : Point K) (sys : FaceSystem .D m) (hL : m.L ≠ 0) (hP : m.P ≠ 0)
    (c0 : 0 < m.b)
    (c1 : 0 < (m.b + ((-1 : ℚ) * m.q)))
    (c2 : 0 < ((2 : ℚ) + ((-1 : ℚ) * m.b) + ((-1 : ℚ) * m.q))) : False := by
  have hc : InCell m.b m.q cellD0Basis := by
    intro a ha
    simp only [cellD0Basis, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl | rfl | rfl <;> norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hb : cellD0.bSub.value m.env = (m.b : K) := by
    change (m.b : K) = (m.b : K)
    exact_mod_cast (show m.b = m.b by linarith)
  have hq : cellD0.qSub.value m.env = (m.q : K) := by
    change (m.q : K) = (m.q : K)
    exact_mod_cast (show m.q = m.q by linarith)
  have H := Leaf.sound sys (d := cellD0) (by decide +kernel) hb hq hc
  have nzguard0 : m.L ≠ 0 := hL
  have nzguard : cellD0.guard.value m.env ≠ 0 := by
    change (((1/64 : ℚ) : K) * (m.L ^ 2)) ≠ 0
    exact (mul_ne_zero (by norm_num) (pow_ne_zero 2 nzguard0))
  have nztarget0 : (m.b : K) ≠ 0 := by exact_mod_cast (show m.b ≠ 0 from ne_of_gt (by linarith))
  have nztarget : cellD0.target.value m.env ≠ 0 := by
    change (((1 : ℚ) : K) * ((m.b : K) ^ 1)) ≠ 0
    exact (mul_ne_zero (by norm_num) (pow_ne_zero 1 nztarget0))
  exact (mul_ne_zero nzguard nztarget) H

/-- D, quadrupole tie. -/
private theorem cellD1Result (m : Point K) (sys : FaceSystem .D m) (hL : m.L ≠ 0) (hP : m.P ≠ 0)
    (c0 : 0 < m.b)
    (c1 : 0 < (m.b + ((-1 : ℚ) * m.q)))
    (c2 : 0 = ((-2 : ℚ) + m.b + m.q)) : False := by
  have hc : InCell m.b m.q cellD1Basis := by
    intro a ha
    simp only [cellD1Basis, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl | rfl | rfl | rfl <;> norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hb : cellD1.bSub.value m.env = (m.b : K) := by
    change (m.b : K) = (m.b : K)
    exact_mod_cast (show m.b = m.b by linarith)
  have hq : cellD1.qSub.value m.env = (m.q : K) := by
    change (((2 : ℚ) : K) + (((-1 : ℚ) : K) * (m.b : K))) = (m.q : K)
    exact_mod_cast (show ((2 : ℚ) + ((-1 : ℚ) * m.b)) = m.q by linarith)
  have H := Leaf.sound sys (d := cellD1) (by decide +kernel) hb hq hc
  have nzguard0 : (m.b : K) ≠ 0 := by exact_mod_cast (show m.b ≠ 0 from ne_of_gt (by linarith))
  have nzguard1 : m.L ≠ 0 := hL
  have nzguard : cellD1.guard.value m.env ≠ 0 := by
    change ((((1/131072 : ℚ) : K) * ((m.b : K) ^ 1)) * (m.L ^ 5)) ≠ 0
    exact (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 nzguard0)) (pow_ne_zero 5 nzguard1))
  have nztarget0 : (m.b : K) ≠ 0 := by exact_mod_cast (show m.b ≠ 0 from ne_of_gt (by linarith))
  have nztarget1 : (((1 : ℚ) : K) + (m.b : K)) ≠ 0 := by exact_mod_cast (show ((1 : ℚ) + m.b) ≠ 0 from ne_of_gt (by linarith))
  have nztarget2 : (((2 : ℚ) : K) + (m.b : K)) ≠ 0 := by exact_mod_cast (show ((2 : ℚ) + m.b) ≠ 0 from ne_of_gt (by linarith))
  have nztarget : cellD1.target.value m.env ≠ 0 := by
    change (((((2 : ℚ) : K) * ((m.b : K) ^ 1)) * ((((1 : ℚ) : K) + (m.b : K)) ^ 1)) * ((((2 : ℚ) : K) + (m.b : K)) ^ 1)) ≠ 0
    exact (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 nztarget0)) (pow_ne_zero 1 nztarget1)) (pow_ne_zero 1 nztarget2))
  exact (mul_ne_zero nzguard nztarget) H

/-- D, large quadrupole. -/
private theorem cellD2Result (m : Point K) (sys : FaceSystem .D m) (hL : m.L ≠ 0) (hP : m.P ≠ 0)
    (c0 : 0 < m.b)
    (c1 : 0 < (m.b + ((-1 : ℚ) * m.q)))
    (c2 : 0 < ((-2 : ℚ) + m.b + m.q)) : False := by
  have hc : InCell m.b m.q cellD2Basis := by
    intro a ha
    simp only [cellD2Basis, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl | rfl | rfl <;> norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hb : cellD2.bSub.value m.env = (m.b : K) := by
    change (m.b : K) = (m.b : K)
    exact_mod_cast (show m.b = m.b by linarith)
  have hq : cellD2.qSub.value m.env = (m.q : K) := by
    change (m.q : K) = (m.q : K)
    exact_mod_cast (show m.q = m.q by linarith)
  have H := Leaf.sound sys (d := cellD2) (by decide +kernel) hb hq hc
  have nzguard0 : m.P ≠ 0 := hP
  have nzguard1 : m.L ≠ 0 := hL
  have nzguard : cellD2.guard.value m.env ≠ 0 := by
    change ((((-1/16 : ℚ) : K) * (m.P ^ 1)) * (m.L ^ 3)) ≠ 0
    exact (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 nzguard0)) (pow_ne_zero 3 nzguard1))
  have nztarget0 : ((m.b : K) + (m.q : K)) ≠ 0 := by exact_mod_cast (show (m.b + m.q) ≠ 0 from ne_of_gt (by linarith))
  have nztarget1 : (((-2 : ℚ) : K) + (m.q : K) + (((2 : ℚ) : K) * (m.b : K))) ≠ 0 := by exact_mod_cast (show ((-2 : ℚ) + m.q + ((2 : ℚ) * m.b)) ≠ 0 from ne_of_gt (by linarith))
  have nztarget : cellD2.target.value m.env ≠ 0 := by
    change ((((1 : ℚ) : K) * (((m.b : K) + (m.q : K)) ^ 1)) * ((((-2 : ℚ) : K) + (m.q : K) + (((2 : ℚ) : K) * (m.b : K))) ^ 1)) ≠ 0
    exact (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 nztarget0)) (pow_ne_zero 1 nztarget1))
  exact (mul_ne_zero nzguard nztarget) H

theorem classify (m : Point K) (sys : FaceSystem .D m) (hL : m.L ≠ 0) (hP : m.P ≠ 0)
    (u0 : 0 < m.b) (u1 : 0 < (m.b + ((-1 : ℚ) * m.q))) : False := by
  rcases lt_trichotomy ((-2 : ℚ) + m.b + m.q) 0 with s2 | s2 | s2
  · apply cellD0Result m sys hL hP <;> linarith
  · apply cellD1Result m sys hL hP <;> linarith
  · apply cellD2Result m sys hL hP <;> linarith

end QS.GermCell.CoverD
