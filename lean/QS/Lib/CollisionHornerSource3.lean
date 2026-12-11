module

public import QS.Lib.CollisionH04Words
public import QS.Data.CollisionHornerSeed3

namespace QS.TStar.Grading.CollisionHorner
open RowProgram

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow9 : coverage Row9 = true := by decide +kernel

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow10 : coverage Row10 = true := by decide +kernel

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow11 : coverage Row11 = true := by decide +kernel

-- Read both velocity bands directly from the frozen lower table.
set_option maxHeartbeats 48000000 in
public theorem modelRow9 : Models (RowProgram.row 9) Row9 :=
  models_lower_chunks 3 Row9 h04Chunks coverRow9 (by decide +kernel) h04Blocks (by decide +kernel)

-- Differentiate the preceding two bands, including the frozen charge.
set_option maxHeartbeats 48000000 in
public theorem modelRow10 : Models (RowProgram.row 10) Row10 :=
  models_of_step (4) modelRow9 coverRow9 coverRow10 (by decide +kernel)

-- Differentiate the preceding two bands, including the frozen charge.
set_option maxHeartbeats 48000000 in
public theorem modelRow11 : Models (RowProgram.row 11) Row11 :=
  models_of_step (4) modelRow10 coverRow10 coverRow11 (by decide +kernel)

end QS.TStar.Grading.CollisionHorner
