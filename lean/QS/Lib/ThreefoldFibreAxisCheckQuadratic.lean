module

public import QS.Lib.ThreefoldFibreAxisJets

public section
namespace QS.ThreefoldFibreProof

-- Only the first three powers in the rescaled frozen base row survive.
set_option maxHeartbeats 3600000 in
theorem axis_quadratic_check (side : Bool) : axisCheck side .quadratic = true := by
  cases side <;> as_aux_lemma => decide +kernel


end QS.ThreefoldFibreProof
