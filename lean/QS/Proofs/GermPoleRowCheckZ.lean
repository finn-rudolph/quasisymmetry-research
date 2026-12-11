module

public import QS.Proofs.GermPoleRows

namespace QS.GermPole

set_option maxRecDepth 16384 in
-- Check the slope and the two field residuals against the full Euler rows.
set_option maxHeartbeats 8000000 in
public theorem rowCheckZ (eq : Equation) (h : used .Z eq = true)
    (ha : eq ≠ .A) (hb : eq ≠ .B) : rowCheck .Z eq = true := by
  cases eq <;> first | contradiction | exact Bool.noConfusion h | decide +kernel

end QS.GermPole
