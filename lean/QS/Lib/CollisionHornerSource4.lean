module

public import QS.Lib.CollisionBandSemantics
import QS.Lib.CollisionHornerBasis
public import QS.Data.CollisionHornerSeed4

namespace QS.TStar.Grading.CollisionHorner
open RowProgram

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow12 : coverage Row12 = true := by decide +kernel

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow13 : coverage Row13 = true := by decide +kernel

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow14 : coverage Row14 = true := by decide +kernel

-- Reassemble this frozen upper seed from its six coefficient tables.
set_option maxHeartbeats 48000000 in
public theorem modelRow12 : Models (RowProgram.row 12) Row12 :=
  models_upper 0 basisForms basisModels basisCovered coverRow12 (by decide +kernel)

-- Differentiate the preceding two bands, including the frozen charge.
set_option maxHeartbeats 48000000 in
public theorem modelRow13 : Models (RowProgram.row 13) Row13 :=
  models_of_step (2) modelRow12 coverRow12 coverRow13 (by decide +kernel)

-- Differentiate the preceding two bands, including the frozen charge.
set_option maxHeartbeats 48000000 in
public theorem modelRow14 : Models (RowProgram.row 14) Row14 :=
  models_of_step (2) modelRow13 coverRow13 coverRow14 (by decide +kernel)

end QS.TStar.Grading.CollisionHorner
