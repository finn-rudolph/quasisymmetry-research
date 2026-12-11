module

public import QS.Lib.CollisionBandSemantics
public import QS.Data.CollisionHornerSeed1

namespace QS.TStar.Grading.CollisionHorner
open RowProgram

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow3 : coverage Row3 = true := by decide +kernel

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow4 : coverage Row4 = true := by decide +kernel

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow5 : coverage Row5 = true := by decide +kernel

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverBasis4 : coverage Basis4 = true := by decide +kernel

-- Read both velocity bands directly from the frozen lower table.
set_option maxHeartbeats 48000000 in
public theorem modelRow3 : Models (RowProgram.row 3) Row3 :=
  models_of_sourceTest (p := .direct (lower 1)) (f := Row3) trivial (by decide +kernel)

-- Differentiate the preceding two bands, including the frozen charge.
set_option maxHeartbeats 48000000 in
public theorem modelRow4 : Models (RowProgram.row 4) Row4 :=
  models_of_step (1) modelRow3 coverRow3 coverRow4 (by decide +kernel)

-- Differentiate the preceding two bands, including the frozen charge.
set_option maxHeartbeats 48000000 in
public theorem modelRow5 : Models (RowProgram.row 5) Row5 :=
  models_of_step (1) modelRow4 coverRow4 coverRow5 (by decide +kernel)

-- This occurrence of the W derivative in the upper basis has zero charge.
set_option maxHeartbeats 48000000 in
public theorem modelBasis4 : Models (basis 4) Basis4 :=
  models_of_step 0 modelRow3 coverRow3 coverBasis4 (by decide +kernel)

end QS.TStar.Grading.CollisionHorner
