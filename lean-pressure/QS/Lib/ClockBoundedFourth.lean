module

public import QS.Lib.ClockEndBalanceMatch
public import QS.Lib.ClockEndBalanceIntegerLift
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

/-! The two fourth-degree sines after the exact increment formulas.
All residues use the same growing phase, and the factor h² in the
order-two tests shifts the projection back to a residue. -/

public section

namespace QS.ClockCurve.Curve.Bounded

open ActiveClock

variable {u : Curve} {w : EndPlace u} (J : IntegerJet w 2 2) {v : ℂ}

theorem slot42 : TransportPairs.slot 4 2 := by unfold TransportPairs.slot; decide
theorem slot44 : TransportPairs.slot 4 4 := by unfold TransportPairs.slot; decide

theorem leading44 (hv : AtValue w (u.cosMode 4 4/u.k^8) v) :
    J.coeff 0 (J.H^4*u.sinMode 4 4) = -Complex.I*v := by
  rw [IntegerJet.H,inv_pow,← pow_mul,inv_mul_eq_div]
  exact J.zero (w.polarized J.pole le_rfl slot44 hv)

theorem second_sine {i : ℕ} (hi : TransportPairs.slot 4 i)
    (hv : AtValue w (u.cosMode 4 i/u.k^4) (Complex.I*(u.n^3*v))) :
    J.coeff 2 (J.H^4*u.sinMode 4 i) = u.n^3*v := by
  have he : J.H^4*u.sinMode 4 i = J.H*(J.H*(u.sinMode 4 i/u.k^4)) := by
    rw [show (4:ℕ) = 2+2 from rfl, pow_add, mul_assoc]
    rw [show J.H^2*u.sinMode 4 i = u.sinMode 4 i/u.k^4 by
      rw [IntegerJet.H,inv_pow,← pow_mul,inv_mul_eq_div]]
    rw [pow_two,mul_assoc]
  rw [he,J.shift,J.shift,J.zero (w.polarized J.pole le_rfl hi hv)]
  linear_combination -(u.n^3*v)*Complex.I_sq

theorem second42_zero (hr : 1/2 < w.index u.k) :
    J.coeff 2 (J.H^4*u.sinMode 4 2) = 0 := by
  obtain ⟨a,ha,_,hm⟩ := w.normalized_mode J.pole le_rfl slot42
    (w.mode_regular le_rfl slot42 (d := 4) (by norm_num; linarith)) 3
  have he : a = 0 := by
    by_contra hn
    have hh := hm hn
    norm_num at hh
    linarith
  rw [second_sine J slot42 ha,he,mul_zero]

end QS.ClockCurve.Curve.Bounded
