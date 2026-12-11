module

public import QS.Lib.CollisionBandSemantics
import QS.Lib.CollisionHornerBasis
public import QS.Data.CollisionHornerSeed6

namespace QS.TStar.Grading.CollisionHorner
open RowProgram

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow18 : coverage Row18 = true := by decide +kernel

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow19 : coverage Row19 = true := by decide +kernel

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow20 : coverage Row20 = true := by decide +kernel

-- Reassemble this frozen upper seed from its six coefficient tables.
set_option maxHeartbeats 48000000 in
public theorem modelRow18 : Models (RowProgram.row 18) Row18 :=
  models_upper 2 basisForms basisModels basisCovered coverRow18 (by decide +kernel)

-- Differentiate the preceding two bands, including the frozen charge.
set_option maxHeartbeats 48000000 in
public theorem modelRow19 : Models (RowProgram.row 19) Row19 :=
  models_of_step (-2) modelRow18 coverRow18 coverRow19 (by decide +kernel)

-- Differentiate the preceding two bands, including the frozen charge.
set_option maxHeartbeats 48000000 in
public theorem modelRow20 : Models (RowProgram.row 20) Row20 :=
  models_of_step (-2) modelRow19 coverRow19 coverRow20 (by decide +kernel)

end QS.TStar.Grading.CollisionHorner
