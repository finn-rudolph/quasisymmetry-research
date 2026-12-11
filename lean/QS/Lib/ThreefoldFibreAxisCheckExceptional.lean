module

public import QS.Lib.ThreefoldFibreAxisJets

public section
namespace QS.ThreefoldFibreProof

-- In the straight chart discard the quadratic terms multiplied by the vanishing ratio 1/a.
set_option maxHeartbeats 5000000 in
theorem axis_exceptional_check (side : Bool) : axisCheck side .exceptional = true := by
  cases side <;> as_aux_lemma => decide +kernel

end QS.ThreefoldFibreProof
