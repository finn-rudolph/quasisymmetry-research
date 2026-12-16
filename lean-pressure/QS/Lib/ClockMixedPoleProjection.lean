module

public import QS.Lib.ClockMixedPoleReduction
import Mathlib.Tactic.NormNum

/-!
# Order-six tests for the two mixed profiles

These are the finite certificate obligations. See swarm/X242/shortcut.md,
coefficients.py and determinants.py for the input dictionary,
projections and exact tests. Each determinant is used over both
roots of its profile quadratic.
-/

public section

namespace QS.ClockCurve.Curve.Mixed

section

variable {s : Scaled} {j : JetData}

/-- Fast pole, no first oscillator. -/
theorem certificate_fast_absent (he : fastEq s.g = 0)
    (hd : s.d₀ = 12*s.Δ+7) (ha : s.A = 0)
    (ht : Scaled.Check s j (-(1/2)) 1 6) : False := sorry

/-- Linear pole, no first oscillator. -/
theorem certificate_linear_absent (he : linearEq s.g = 0)
    (hd : s.d₀ = 8+400/583) (ha : s.A = 0)
    (ht : Scaled.Check s j (20/583) 0 6) : False := sorry

/-- Fast pole, first oscillator present. -/
theorem certificate_fast_present (he : fastEq s.g = 0)
    (hd : s.d₀ = 12*s.Δ+7) (ha : s.A ≠ 0)
    (ht : Scaled.Check s j (-(1/2)) 1 6) : False := sorry

/-- Linear pole, first oscillator present. -/
theorem certificate_linear_present (he : linearEq s.g = 0)
    (hd : s.d₀ = 8+400/583) (ha : s.A ≠ 0)
    (ht : Scaled.Check s j (20/583) 0 6) : False := sorry

end

variable {s : Parameters} {j : JetData}

theorem fast_absent (h : s.Valid) (he : fastEq s.g = 0)
    (hd : s.d₀ = 12*s.Δ+7) (ha : s.amp 1 1 = 0)
    (ht : JetData.Test s j (-(1/2)) 1 6) : False := by
  have hc := Transform.check h (by simp [map_ofNat]) (by simp) ht
  exact certificate_fast_absent (s := s.scale) he (by rw [h.delta_eq]; exact hd) (h.zero_A.mpr ha) hc

theorem linear_absent (h : s.Valid) (he : linearEq s.g = 0)
    (hd : s.d₀ = 8+400/583) (ha : s.amp 1 1 = 0)
    (ht : JetData.Test s j (20/583) 0 6) : False := by
  have hc := Transform.check h (by simp [map_ofNat]) (by simp) ht
  exact certificate_linear_absent (s := s.scale) he hd (h.zero_A.mpr ha) hc

theorem fast_present (h : s.Valid) (he : fastEq s.g = 0)
    (hd : s.d₀ = 12*s.Δ+7) (ha : s.amp 1 1 ≠ 0)
    (ht : JetData.Test s j (-(1/2)) 1 6) : False := by
  have hc := Transform.check h (by simp [map_ofNat]) (by simp) ht
  exact certificate_fast_present (s := s.scale) he (by rw [h.delta_eq]; exact hd) (mt h.zero_A.mp ha) hc

theorem linear_present (h : s.Valid) (he : linearEq s.g = 0)
    (hd : s.d₀ = 8+400/583) (ha : s.amp 1 1 ≠ 0)
    (ht : JetData.Test s j (20/583) 0 6) : False := by
  have hc := Transform.check h (by simp [map_ofNat]) (by simp) ht
  exact certificate_linear_present (s := s.scale) he hd (mt h.zero_A.mp ha) hc

end QS.ClockCurve.Curve.Mixed
