module

public import QS.Lib.CollisionHornerChecks
public import QS.Data.CollisionHornerSeed6

namespace QS.TStar.Grading.CollisionHorner

-- The two components keep all six correction variables independent.
set_option maxHeartbeats 48000000 in
public theorem chartRow18 (im : Bool) : chartTest Row18 18 im = true := by
  cases im <;> as_aux_lemma => decide +kernel

-- The two components keep all six correction variables independent.
set_option maxHeartbeats 48000000 in
public theorem chartRow19 (im : Bool) : chartTest Row19 19 im = true := by
  cases im <;> as_aux_lemma => decide +kernel

-- The two components keep all six correction variables independent.
set_option maxHeartbeats 48000000 in
public theorem chartRow20 (im : Bool) : chartTest Row20 20 im = true := by
  cases im <;> as_aux_lemma => decide +kernel

end QS.TStar.Grading.CollisionHorner
