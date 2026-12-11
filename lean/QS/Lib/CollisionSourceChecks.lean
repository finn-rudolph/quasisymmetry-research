module

public import QS.Lib.CollisionSymbolicRows
import QS.Lib.CollisionSourceRow00
import QS.Lib.CollisionSourceRow01
import QS.Lib.CollisionSourceRow02
import QS.Lib.CollisionSourceRow03
import QS.Lib.CollisionSourceRow04
import QS.Lib.CollisionSourceRow05
import QS.Lib.CollisionSourceRow06
import QS.Lib.CollisionSourceRow07
import QS.Lib.CollisionSourceRow08
import QS.Lib.CollisionSourceRow09
import QS.Lib.CollisionSourceRow10
import QS.Lib.CollisionSourceRow11
import QS.Lib.CollisionSourceRow12
import QS.Lib.CollisionSourceRow13
import QS.Lib.CollisionSourceRow14
import QS.Lib.CollisionSourceRow15
import QS.Lib.CollisionSourceRow16
import QS.Lib.CollisionSourceRow17
import QS.Lib.CollisionSourceRow18
import QS.Lib.CollisionSourceRow19
import QS.Lib.CollisionSourceRow20
import QS.Lib.CollisionSourceRow21
import QS.Lib.CollisionSourceRow22
import QS.Lib.CollisionSourceRow23
import Mathlib.Tactic.FinCases

namespace QS.TStar.Grading

public theorem collisionSource_checked (i : Fin 24) (im : Bool) : rawBandCheck i im = true := by
  fin_cases i
  · exact collisionSourceRow00 im
  · exact collisionSourceRow01 im
  · exact collisionSourceRow02 im
  · exact collisionSourceRow03 im
  · exact collisionSourceRow04 im
  · exact collisionSourceRow05 im
  · exact collisionSourceRow06 im
  · exact collisionSourceRow07 im
  · exact collisionSourceRow08 im
  · exact collisionSourceRow09 im
  · exact collisionSourceRow10 im
  · exact collisionSourceRow11 im
  · exact collisionSourceRow12 im
  · exact collisionSourceRow13 im
  · exact collisionSourceRow14 im
  · exact collisionSourceRow15 im
  · exact collisionSourceRow16 im
  · exact collisionSourceRow17 im
  · exact collisionSourceRow18 im
  · exact collisionSourceRow19 im
  · exact collisionSourceRow20 im
  · exact collisionSourceRow21 im
  · exact collisionSourceRow22 im
  · exact collisionSourceRow23 im

end QS.TStar.Grading
