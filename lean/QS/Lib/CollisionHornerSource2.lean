module

public import QS.Lib.CollisionBandSemantics
public import QS.Data.CollisionHornerSeed2

namespace QS.TStar.Grading.CollisionHorner
open RowProgram

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow6 : coverage Row6 = true := by decide +kernel

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow7 : coverage Row7 = true := by decide +kernel

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverRow8 : coverage Row8 = true := by decide +kernel

-- Compare the factored expression with both sparse coefficient lists on generic letters.
set_option maxHeartbeats 48000000 in
public theorem coverBasis5 : coverage Basis5 = true := by decide +kernel

-- Read both velocity bands directly from the frozen lower table.
set_option maxHeartbeats 48000000 in
public theorem modelRow6 : Models (RowProgram.row 6) Row6 :=
  models_of_sourceTest (p := .direct (lower 2)) (f := Row6) trivial (by decide +kernel)

-- Differentiate the preceding two bands, including the frozen charge.
set_option maxHeartbeats 48000000 in
public theorem modelRow7 : Models (RowProgram.row 7) Row7 :=
  models_of_step (-1) modelRow6 coverRow6 coverRow7 (by decide +kernel)

-- Differentiate the preceding two bands, including the frozen charge.
set_option maxHeartbeats 48000000 in
public theorem modelRow8 : Models (RowProgram.row 8) Row8 :=
  models_of_step (-1) modelRow7 coverRow7 coverRow8 (by decide +kernel)

-- This occurrence of the W derivative in the upper basis has zero charge.
set_option maxHeartbeats 48000000 in
public theorem modelBasis5 : Models (basis 5) Basis5 :=
  models_of_step 0 modelRow6 coverRow6 coverBasis5 (by decide +kernel)

end QS.TStar.Grading.CollisionHorner
