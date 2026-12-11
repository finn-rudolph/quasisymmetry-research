module

public import QS.Lib.ThreefoldFibreAxisJets

public section
namespace QS.ThreefoldFibreProof

-- The combination uses the degree-three jets of the two original seed rows.
set_option maxHeartbeats 8000000 in
theorem axis_cubic_check (side : Bool) : axisCheck side .cubic = true := by
  cases side <;> as_aux_lemma => decide +kernel


end QS.ThreefoldFibreProof
