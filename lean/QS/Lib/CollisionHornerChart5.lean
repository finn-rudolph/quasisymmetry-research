module

public import QS.Lib.CollisionHornerChecks
public import QS.Data.CollisionHornerSeed5

namespace QS.TStar.Grading.CollisionHorner

-- The two components keep all six correction variables independent.
set_option maxHeartbeats 48000000 in
public theorem chartRow15 (im : Bool) : chartTest Row15 15 im = true := by
  cases im <;> as_aux_lemma => decide +kernel

-- The two components keep all six correction variables independent.
set_option maxHeartbeats 48000000 in
public theorem chartRow16 (im : Bool) : chartTest Row16 16 im = true := by
  cases im <;> as_aux_lemma => decide +kernel

-- The two components keep all six correction variables independent.
set_option maxHeartbeats 48000000 in
public theorem chartRow17 (im : Bool) : chartTest Row17 17 im = true := by
  cases im <;> as_aux_lemma => decide +kernel

end QS.TStar.Grading.CollisionHorner
