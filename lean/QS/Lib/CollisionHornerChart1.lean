module

public import QS.Lib.CollisionHornerChecks
public import QS.Data.CollisionHornerSeed1

namespace QS.TStar.Grading.CollisionHorner

-- The two components keep all six correction variables independent.
set_option maxHeartbeats 48000000 in
public theorem chartRow3 (im : Bool) : chartTest Row3 3 im = true := by
  cases im <;> as_aux_lemma => decide +kernel

-- The two components keep all six correction variables independent.
set_option maxHeartbeats 48000000 in
public theorem chartRow4 (im : Bool) : chartTest Row4 4 im = true := by
  cases im <;> as_aux_lemma => decide +kernel

-- The two components keep all six correction variables independent.
set_option maxHeartbeats 48000000 in
public theorem chartRow5 (im : Bool) : chartTest Row5 5 im = true := by
  cases im <;> as_aux_lemma => decide +kernel

end QS.TStar.Grading.CollisionHorner
