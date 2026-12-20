module

public import QS.Defs.CircularVacuum

/-! Lane M312 (part (i) of the circular vacuum collar): existence of the analytic solution
`IsCircularVacuumSolution`, by Cauchy–Kovalevskaya along the noncharacteristic circle.
The interface is owned by M313 (`QS.Defs.CircularVacuum`). -/

namespace QS

/-- The vacuum Grad–Shafranov Cauchy problem on the circle has a solution on a strip. -/
public theorem exists_circularVacuumSolution :
    ∃ (δ : ℝ) (Y : ℝ × ℝ → ℝ × ℝ), IsCircularVacuumSolution δ Y := sorry

end QS
