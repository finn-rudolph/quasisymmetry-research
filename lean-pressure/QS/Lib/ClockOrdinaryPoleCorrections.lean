module

public import QS.Lib.ClockOrdinaryPoleCancel
public import QS.Lib.ClockOrdinaryPoleTable
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite comparisons still needed after the leading balances.
All local residues may be complex. The profile parameters are real. -/

@[expose] public section

namespace QS.ClockCurve.Curve.OrdinaryPole

open TaylorField LaurentSeries ActiveClock IntermediateField Ramification Cert RowLift

noncomputable section

variable {u : Curve} {v : Place} {r y a : ℂ}

/-- X151 I and X152 M. N at orders one and two, Q at two,
and Riccati at two. The first equation is read after the N₂ test.
In 1/k the quadratic coefficient of x/k is 2 r n². -/
theorem fast_second (h : Middle u v 0 r 0) (hr : r^2 = -1/4) :
    ∃ a : ℂ, FastTerms u v r a ∧
      (12*u.Δ+7-u.d₀)*u.n = 12*a*u.B := sorry

/-- X151 I at M₃ with the odd profile entries zero. -/
theorem fast_third (h : Middle u v 0 r 0) (hr : r^2 = -1/4) (g : FastTerms u v r a)
    (hb : u.B = 0) (hc : u.C₂₁ = 0) (hd : u.d₀ = 12*u.Δ+7) :
    u.C₀ = -u.d₀^2/120 - u.d₀/10 + 13/40 := sorry

/-- X152 M part 3, the order-one reduced B test at bounded spin
after the first lift of Q, C and Riccati. -/
theorem linear_first (h : LinearTilt u v r 0) (hs : slope u v = 1)
    (hr : r^2 = 5/583) (hd : u.d₀ = 8+20*(0:ℂ)^2+80*r^2)
    (hn : Near v (u.cosMode 1 1) a) (hm : Linear.profile u 1 r 0 a = 0)
    (hf : u.Full) (ha : u.present 1 1 ∨ u.present 2 2) :
    u.B = 0 ∧ LinearTerms u v r := sorry

/-- X152 M part 3. The four reduced divergent-spin conditions,
using the logarithmic profile, B through order four and A₄₂ at three. -/
theorem divergent_false (h : LinearTilt u v r y) (hs : slope u v = 1)
    (hr : r^2 = -3711/57904) (hy : y^2 = 29/16 - 4*r^2)
    (hd : u.d₀ = 177/4) (hn : Near v (u.cosMode 1 1) a) (hm : Linear.profile u 1 r y a = 0)
    (hf : u.Full) (ha : u.present 1 1 ∨ u.present 2 2) : False := sorry

theorem fast_real (g : FastTerms u v r a)
    (he : (12*u.Δ+7-u.d₀)*u.n = 12*a*u.B) : u.B = 0 ∧ u.d₀ = 12*u.Δ+7 := by
  have hh : (12*u.Δ+7-u.d₀)^2 + 72*u.B^2 = 0 := by
    apply mul_right_cancel₀ (pow_ne_zero 2 u.nn)
    rw [add_mul,← mul_pow,he,zero_mul]
    linear_combination 144*u.B^2*g.sq
  let d : ℝ := 12*(u.d.profiles.b 0 2 - u.d.profiles.b 2 0)+7 -
    (2-4*u.d.profiles.b 2 0+2*u.d.profiles.b 0 2-u.d.profiles.pp)
  have hz : d^2 + 72*(u.d.profiles.b 1 1)^2 = 0 := by
    apply Complex.ofReal_injective
    unfold d
    push_cast
    exact hh
  have hb : u.B = 0 := Complex.ofReal_eq_zero.mpr (by nlinarith [sq_nonneg d])
  rw [hb,mul_zero] at he
  exact ⟨hb,(sub_eq_zero.mp ((mul_eq_zero.mp he).resolve_right u.nn)).symm⟩

end

end QS.ClockCurve.Curve.OrdinaryPole
