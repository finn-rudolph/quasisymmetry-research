module

public import QS.Lib.CollisionHornerChecks
public import QS.Data.CollisionHornerSeed3

namespace QS.TStar.Grading.CollisionHorner

-- The two components keep all six correction variables independent.
set_option maxHeartbeats 48000000 in
public theorem chartRow9 (im : Bool) : chartTest Row9 9 im = true := by
  cases im <;> as_aux_lemma => decide +kernel

-- The two components keep all six correction variables independent.
set_option maxHeartbeats 48000000 in
public theorem chartRow10 (im : Bool) : chartTest Row10 10 im = true := by
  cases im <;> as_aux_lemma => decide +kernel

-- The two components keep all six correction variables independent.
set_option maxHeartbeats 48000000 in
public theorem chartRow11 (im : Bool) : chartTest Row11 11 im = true := by
  cases im <;> as_aux_lemma => decide +kernel

end QS.TStar.Grading.CollisionHorner
