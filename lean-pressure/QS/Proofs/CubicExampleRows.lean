module

public import QS.Proofs.CubicExampleSubstitution

/-! The inverse and all six rows, checked directly from the profiles of
gen/cubic_example.py. No P6 or elimination identities are used. -/

public section

namespace QS.CubicExample

theorem inverse : clears inverseEq [] = true := by decide +kernel

-- One kernel reduction multiplies and divides the univariate polynomials
-- for all 2268 raw terms and the three cubic corrections.
set_option maxHeartbeats 32000000 in
theorem rows : allRows = true := by decide +kernel

end QS.CubicExample
