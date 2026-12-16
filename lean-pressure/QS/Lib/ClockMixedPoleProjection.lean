module

public import QS.Lib.ClockMixedPoleLiftEnd

/-!
# Order-six tests for the two mixed profiles

These are the finite certificate obligations. See swarm/X242 for the
input dictionary and elimination. The conjugate oscillator coefficients
are retained in JetData.slots, including the free first harmonic of row 3.
-/

public section

namespace QS.ClockCurve.Curve.Mixed

variable {s : Parameters} {j : JetData}

/-- Fast pole, no first oscillator. -/
theorem fast_absent (h : s.Valid) (he : fastEq s.g = 0)
    (hd : s.d₀ = 12*s.Δ+7) (ha : s.amp 1 1 = 0)
    (ht : JetData.Test s j (-(1/2)) 1 6) : False := sorry

/-- Linear pole, no first oscillator. -/
theorem linear_absent (h : s.Valid) (he : linearEq s.g = 0)
    (hd : s.d₀ = 8+400/583) (ha : s.amp 1 1 = 0)
    (ht : JetData.Test s j (20/583) 0 6) : False := sorry

/-- Fast pole, first oscillator present. -/
theorem fast_present (h : s.Valid) (he : fastEq s.g = 0)
    (hd : s.d₀ = 12*s.Δ+7) (ha : s.amp 1 1 ≠ 0)
    (ht : JetData.Test s j (-(1/2)) 1 6) : False := sorry

/-- Linear pole, first oscillator present. -/
theorem linear_present (h : s.Valid) (he : linearEq s.g = 0)
    (hd : s.d₀ = 8+400/583) (ha : s.amp 1 1 ≠ 0)
    (ht : JetData.Test s j (20/583) 0 6) : False := sorry

end QS.ClockCurve.Curve.Mixed
