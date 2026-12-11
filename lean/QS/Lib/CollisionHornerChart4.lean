module

public import QS.Lib.CollisionHornerChecks
public import QS.Data.CollisionHornerSeed4

namespace QS.TStar.Grading.CollisionHorner

-- The two components keep all six correction variables independent.
set_option maxHeartbeats 48000000 in
public theorem chartRow12 (im : Bool) : chartTest Row12 12 im = true := by
  cases im <;> as_aux_lemma => decide +kernel

-- The two components keep all six correction variables independent.
set_option maxHeartbeats 48000000 in
public theorem chartRow13 (im : Bool) : chartTest Row13 13 im = true := by
  cases im <;> as_aux_lemma => decide +kernel

-- The two components keep all six correction variables independent.
set_option maxHeartbeats 48000000 in
public theorem chartRow14 (im : Bool) : chartTest Row14 14 im = true := by
  cases im <;> as_aux_lemma => decide +kernel

end QS.TStar.Grading.CollisionHorner
