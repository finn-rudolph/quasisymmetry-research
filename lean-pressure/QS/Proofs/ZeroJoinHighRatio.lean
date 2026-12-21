module

public import QS.Proofs.ZeroJoinHighPeriodic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Periodicity rules out the exceptional nonconstant solutions of the
Wronskian equation. The normal correction M may be any dot-constant
analytic trace. -/

public section

namespace QS.Meridian.High.Point.View

variable {A₀ : ℝ}

variable {b : Point A₀} {K : Type} [Field K] {v : b.View K} {x M : K}

theorem d_one (v : b.View K) : v.dot 1 = 0 := by
  have h := v.dprod 1 1
  simp only [one_mul,mul_one] at h
  exact add_left_cancel (h.symm.trans (add_zero _).symm)

theorem d_two (v : b.View K) : v.dot 2 = 0 := by
  rw [← one_add_one_eq_two,map_add,v.d_one,zero_add]

theorem Ratio.wronskian (hx : v.Ratio x) (h : 3*(v.dot x)^2 - 2*x*v.dot (v.dot x) = 0) :
    v.dot x = 0 := by
  by_contra hn
  let z := -2*x*(v.dot x)⁻¹
  have hz : v.Ratio z := ((Analytic.two.neg.ratio.mul hx).mul (hx.dot.inv hn))
  have he : z*v.dot x = -2*x := by unfold z; rw [mul_assoc,inv_mul_cancel₀ hn,mul_one]
  apply hz.no_one
  have hd := congrArg v.dot he
  rw [v.dprod z (v.dot x),v.dprod (-2) x,map_neg,v.d_two] at hd
  apply mul_right_cancel₀ (pow_ne_zero 2 hn)
  linear_combination (v.dot x)*hd - v.dot (v.dot x)*he - h

theorem Ratio.affine (hx : v.Ratio x) (h : v.dot (v.dot x) = 0) : v.dot x = 0 := by
  by_contra hn
  apply (hx.mul (hx.dot.inv hn)).no_one
  have hd := congrArg v.dot (show x*(v.dot x)⁻¹*v.dot x = x by
    rw [mul_assoc,inv_mul_cancel₀ hn,mul_one])
  rw [v.dprod,h,mul_zero,add_zero] at hd
  exact mul_right_cancel₀ hn (hd.trans (one_mul _).symm)

theorem Ratio.solve (hx : v.Ratio x) (hm : v.Analytic M) (h₀ : v.dot M = 0)
    (h : 3*(v.dot (v.dot x + M))^2 -
      2*(v.dot x + M)*v.dot (v.dot (v.dot x + M)) = 0) :
    ∃ c : ℝ, x = v.num c := by
  have he := (hx.dot.add hm.ratio).wronskian h
  rw [map_add,h₀,add_zero] at he
  exact hx.constant (hx.affine he)

end QS.Meridian.High.Point.View
