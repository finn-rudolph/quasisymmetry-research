module

public import QS.Lib.CollisionBandSemantics
import QS.Lib.CollisionHornerBasis
public import QS.Data.CollisionHornerSeed5

namespace QS.TStar.Grading.CollisionHorner
open RowProgram

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow15 : coverage Row15 = true := by decide +kernel

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow16 : coverage Row16 = true := by decide +kernel

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow17 : coverage Row17 = true := by decide +kernel

-- Reassemble this frozen upper seed from its six coefficient tables.
set_option maxHeartbeats 48000000 in
public theorem modelRow15 : Models (RowProgram.row 15) Row15 :=
  models_upper 1 basisForms basisModels basisCovered coverRow15 (by decide +kernel)

-- Differentiate the preceding two bands, including the frozen charge.
set_option maxHeartbeats 48000000 in
public theorem modelRow16 : Models (RowProgram.row 16) Row16 :=
  models_of_step (0) modelRow15 coverRow15 coverRow16 (by decide +kernel)

-- Differentiate the preceding two bands, including the frozen charge.
set_option maxHeartbeats 48000000 in
public theorem modelRow17 : Models (RowProgram.row 17) Row17 :=
  models_of_step (0) modelRow16 coverRow16 coverRow17 (by decide +kernel)

end QS.TStar.Grading.CollisionHorner
