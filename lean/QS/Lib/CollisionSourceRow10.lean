module

public import QS.Lib.CollisionSymbolicRows

namespace QS.TStar.Grading

-- Computes both first-order components of the charged source row, including all six free directions.
set_option maxHeartbeats 96000000 in
public theorem collisionSourceRow10 (im : Bool) : rawBandCheck 10 im = true := by
  cases im <;> as_aux_lemma => decide +kernel

end QS.TStar.Grading
