module

public import QS.Lib.PressureInputRow3PUX

/-! M205. Row 3, stage 8: `Pu` of the shape of degree 3 (from `wxL`). One heavy kernel check per module (the theorems of one file are checked in parallel, and two stages together
exceed 4 GB); the modules form a chain, so that they are also built one after the other. -/

@[expose] public section

namespace QS.PressureInput

open QS QS.Cert QS.PressureRowModel QS.PressureInput.Data

noncomputable section

def puxL : OTab := some (pux_N, pux_T)

theorem pux_check : eqvO (PuOf 3 (pilotIns 3) wxL x3T) puxL = true := by decide +kernel

end

end QS.PressureInput
