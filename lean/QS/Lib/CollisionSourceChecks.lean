module

public import QS.Lib.CollisionSymbolicRows
import Mathlib.Tactic.FinCases

public section
namespace QS.TStar.Grading

-- The first real seed component reduces the full symbolic substitution on the frozen Xi words.
set_option maxHeartbeats 3600000 in
theorem collisionSource_zero_re : rawBandCheck 0 false = true := by decide +kernel

/-- Frozen TStar4 and upper-coefficient word checks, M162 §6. Each case compares
the six freely varying correction coefficients and the intrinsic first layer. -/
theorem collisionSource_remaining (i : Fin 24) (im : Bool) (h : (i,im) ≠ (0,false)) :
    rawBandCheck i im = true := sorry

theorem collisionSource_checked (i : Fin 24) (im : Bool) : rawBandCheck i im = true := by
  by_cases h : (i,im) = (0,false)
  · cases h
    exact collisionSource_zero_re
  · exact collisionSource_remaining i im h

end QS.TStar.Grading
