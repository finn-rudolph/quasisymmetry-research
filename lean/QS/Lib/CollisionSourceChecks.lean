module

public import QS.Lib.CollisionBandSemantics
public import QS.Lib.CollisionHornerSource0
public import QS.Lib.CollisionHornerChart0
public import QS.Lib.CollisionHornerSource1
public import QS.Lib.CollisionHornerChart1
public import QS.Lib.CollisionHornerSource2
public import QS.Lib.CollisionHornerChart2
public import QS.Lib.CollisionHornerSource3
public import QS.Lib.CollisionHornerChart3
public import QS.Lib.CollisionHornerSource4
public import QS.Lib.CollisionHornerChart4
public import QS.Lib.CollisionHornerSource5
public import QS.Lib.CollisionHornerChart5
public import QS.Lib.CollisionHornerSource6
public import QS.Lib.CollisionHornerChart6
public import QS.Lib.CollisionHornerSource7
public import QS.Lib.CollisionHornerChart7
import Mathlib.Tactic.FinCases

@[expose] public section
namespace QS.TStar.Grading.CollisionHorner

def frozenForms : Fin 24 → Form :=
  ![Row0, Row1, Row2, Row3, Row4, Row5, Row6, Row7, Row8, Row9, Row10, Row11, Row12, Row13, Row14, Row15, Row16, Row17, Row18, Row19, Row20, Row21, Row22, Row23]

theorem frozenForm_models (i : Fin 24) : Models (RowProgram.row i) (frozenForms i) := by
  fin_cases i
  · exact modelRow0
  · exact modelRow1
  · exact modelRow2
  · exact modelRow3
  · exact modelRow4
  · exact modelRow5
  · exact modelRow6
  · exact modelRow7
  · exact modelRow8
  · exact modelRow9
  · exact modelRow10
  · exact modelRow11
  · exact modelRow12
  · exact modelRow13
  · exact modelRow14
  · exact modelRow15
  · exact modelRow16
  · exact modelRow17
  · exact modelRow18
  · exact modelRow19
  · exact modelRow20
  · exact modelRow21
  · exact modelRow22
  · exact modelRow23

theorem frozenForm_chart (i : Fin 24) (im : Bool) : chartTest (frozenForms i) i im=true := by
  fin_cases i
  · exact chartRow0 im
  · exact chartRow1 im
  · exact chartRow2 im
  · exact chartRow3 im
  · exact chartRow4 im
  · exact chartRow5 im
  · exact chartRow6 im
  · exact chartRow7 im
  · exact chartRow8 im
  · exact chartRow9 im
  · exact chartRow10 im
  · exact chartRow11 im
  · exact chartRow12 im
  · exact chartRow13 im
  · exact chartRow14 im
  · exact chartRow15 im
  · exact chartRow16 im
  · exact chartRow17 im
  · exact chartRow18 im
  · exact chartRow19 im
  · exact chartRow20 im
  · exact chartRow21 im
  · exact chartRow22 im
  · exact chartRow23 im

end QS.TStar.Grading.CollisionHorner
