module

public import QS.Statements.CurvePoleCells
public import QS.Proofs.GermPoleBridge
import QS.Proofs.GermPoleClassification
import QS.Proofs.GermPoleRowCheckZ
import QS.Proofs.GermPoleRowCheckC
import QS.Proofs.GermPoleRowCheckD
import QS.Proofs.GermPoleEarlyza
import QS.Proofs.GermPoleLateza
import QS.Proofs.GermPoleEarlyzb
import QS.Proofs.GermPoleLatezb
import QS.Proofs.GermPoleEarlycb
import QS.Proofs.GermPoleLatecb
import QS.Proofs.GermPoleEarlydb
import QS.Proofs.GermPoleLatedb

namespace QS.GermPole

private theorem comparisons : Comparisons := by
  intro ch eq hu
  by_cases h : eq = .A ∨ eq = .B
  · rw [if_pos h]
    rcases h with rfl | rfl <;> cases ch
    · exact ⟨earlyZA,lateZA⟩
    · exact Bool.noConfusion hu
    · exact Bool.noConfusion hu
    · exact ⟨earlyZB,lateZB⟩
    · exact ⟨earlyCB,lateCB⟩
    · exact ⟨earlyDB,lateDB⟩
  · rw [if_neg h]
    rcases not_or.mp h with ⟨ha,hb⟩
    cases ch
    · exact rowCheckZ eq hu ha hb
    · exact rowCheckC eq hu ha hb
    · exact rowCheckD eq hu ha hb

end QS.GermPole

public theorem QS.GermPoleCells.proof : QS.GermPoleCells :=
  QS.GermPole.germ_of_comparisons QS.GermPole.comparisons

public theorem QS.CurvePoleCells.proof : QS.CurvePoleCells :=
  QS.curvePoleCells_of_germ QS.GermPoleCells.proof
