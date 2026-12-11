module

public import QS.Lib.CollisionBandSemantics
public import QS.Data.CollisionHornerSeed0

namespace QS.TStar.Grading.CollisionHorner
open RowProgram

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow0 : coverage Row0 = true := by decide +kernel

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow1 : coverage Row1 = true := by decide +kernel

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow2 : coverage Row2 = true := by decide +kernel

-- Read both velocity bands directly from the frozen lower table.
set_option maxHeartbeats 48000000 in
public theorem modelRow0 : Models (RowProgram.row 0) Row0 :=
  models_of_sourceTest (p := .direct (lower 0)) (f := Row0) trivial (by decide +kernel)

-- Differentiate the preceding two bands, including the frozen charge.
set_option maxHeartbeats 48000000 in
public theorem modelRow1 : Models (RowProgram.row 1) Row1 :=
  models_of_step (0) modelRow0 coverRow0 coverRow1 (by decide +kernel)

-- Differentiate the preceding two bands, including the frozen charge.
set_option maxHeartbeats 48000000 in
public theorem modelRow2 : Models (RowProgram.row 2) Row2 :=
  models_of_step (0) modelRow1 coverRow1 coverRow2 (by decide +kernel)

end QS.TStar.Grading.CollisionHorner
