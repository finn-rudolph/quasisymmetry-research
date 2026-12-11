module

public import QS.Lib.CollisionBandSemantics
import QS.Lib.CollisionHornerBasis
public import QS.Data.CollisionHornerSeed7

namespace QS.TStar.Grading.CollisionHorner
open RowProgram

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow21 : coverage Row21 = true := by decide +kernel

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow22 : coverage Row22 = true := by decide +kernel

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow23 : coverage Row23 = true := by decide +kernel

-- Reassemble this frozen upper seed from its six coefficient tables.
set_option maxHeartbeats 48000000 in
public theorem modelRow21 : Models (RowProgram.row 21) Row21 :=
  models_upper 3 basisForms basisModels basisCovered coverRow21 (by decide +kernel)

-- Differentiate the preceding two bands, including the frozen charge.
set_option maxHeartbeats 48000000 in
public theorem modelRow22 : Models (RowProgram.row 22) Row22 :=
  models_of_step (-4) modelRow21 coverRow21 coverRow22 (by decide +kernel)

-- Differentiate the preceding two bands, including the frozen charge.
set_option maxHeartbeats 48000000 in
public theorem modelRow23 : Models (RowProgram.row 23) Row23 :=
  models_of_step (-4) modelRow22 coverRow22 coverRow23 (by decide +kernel)

end QS.TStar.Grading.CollisionHorner
