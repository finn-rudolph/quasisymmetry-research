module

public import QS.Lib.CollisionSeedChunks
public import QS.Data.CollisionH04Chunks
import Mathlib.Tactic.FinCases

public section
namespace QS.TStar.Grading.CollisionHorner

-- Each independent kernel comparison reads at most eight of the 99 original H04 chunks.
set_option maxHeartbeats 16000000 in
theorem h04Blocks (i : Fin 13) : checkedBlock 6 11 Data.R3_H04 h04Chunks i.val=true := by
  fin_cases i <;> as_aux_lemma => decide +kernel

end QS.TStar.Grading.CollisionHorner
