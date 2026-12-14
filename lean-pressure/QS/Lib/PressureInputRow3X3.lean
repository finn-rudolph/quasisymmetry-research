module

public import QS.Lib.PressureInputRow3PU
public import QS.Data.PressureInputRow3DataX

/-! M205. Row 3, stage 6: `Pv` of `beforeFree d 3`, and the shape of degree 3 (`x3T`, `advance` with the free term). One heavy kernel check per module (the theorems of one file are checked in parallel, and two stages together
exceed 4 GB); the modules form a chain, so that they are also built one after the other. -/

@[expose] public section

namespace QS.PressureInput

open QS QS.Cert QS.PressureRowModel QS.PressureInput.Data

noncomputable section

def pv3L : OTab := some (pv3_N, pv3_T)

theorem pv3_check : eqvO (PvO 3 (pilotIns 3) bf3T) pv3L = true := by decide +kernel

/-- The shape of degree 3. -/
def x3T : TTab := advTOf (pilotIns 3) 3 bf3T (termOf 3 pu3L pv3L 3)

end

end QS.PressureInput
