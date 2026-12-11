module

public import QS.Lib.CollisionUpperBand
public import QS.Lib.CollisionHornerSource0
public import QS.Lib.CollisionHornerSource1
public import QS.Lib.CollisionHornerSource2
public import QS.Lib.CollisionHornerSource3
import Mathlib.Tactic.FinCases

@[expose] public section
namespace QS.TStar.Grading.CollisionHorner
open RowProgram

def basisForms : Fin 6 → Form := ![Row0,Row3,Row6,Row9,Basis4,Basis5]

theorem basisModels (j : Fin 6) : Models (basis j) (basisForms j) := by
  fin_cases j
  · exact modelRow0
  · exact modelRow3
  · exact modelRow6
  · exact modelRow9
  · exact modelBasis4
  · exact modelBasis5

theorem basisCovered (j : Fin 6) : coverage (basisForms j)=true := by
  fin_cases j
  · exact coverRow0
  · exact coverRow3
  · exact coverRow6
  · exact coverRow9
  · exact coverBasis4
  · exact coverBasis5

end QS.TStar.Grading.CollisionHorner
