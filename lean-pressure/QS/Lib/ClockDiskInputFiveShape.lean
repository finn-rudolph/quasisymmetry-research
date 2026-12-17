module

public import QS.Lib.ClockDiskInputFive

/-! Equations defining the common change of shape in ClockDiskInputShape.
The six coefficients of each quintic are independent kernel reductions.
The support check rules out any terms of other degrees. -/

public section

namespace QS.PressurePlace.Quintic

open PressureInput Corrections

private theorem by_degree {e : ℕ → ℕ → OTab} {r : OTab}
    (hs : supported r = true)
    (h0 : test e r 0 = true) (h1 : test e r 1 = true) (h2 : test e r 2 = true)
    (h3 : test e r 3 = true) (h4 : test e r 4 = true) (h5 : test e r 5 = true) :
    Corrections.check e r = true := by
  rw [Corrections.check, Bool.and_eq_true, show List.range 6 = [0, 1, 2, 3, 4, 5] by decide]
  simp only [List.all_cons, List.all_nil, Bool.and_eq_true]
  exact ⟨hs, h0, h1, h2, h3, h4, h5, True.intro⟩

-- Kernel reduction checks the quartic pivot and all 425796 terms of the three quintic corrections.
set_option maxHeartbeats 1000000000
set_option maxRecDepth 2000000

theorem checked_pivot4 : steps.checkPivot = true := by decide +kernel

theorem checked_euler5 : steps.checkEuler = true := by
  unfold checkEuler
  apply by_degree <;> decide +kernel

theorem checked_long5 : steps.checkNormal = true := by
  unfold checkNormal
  apply by_degree <;> decide +kernel

theorem checked_jac5 : steps.checkBinormal = true := by
  unfold checkBinormal
  apply by_degree <;> decide +kernel

end QS.PressurePlace.Quintic
