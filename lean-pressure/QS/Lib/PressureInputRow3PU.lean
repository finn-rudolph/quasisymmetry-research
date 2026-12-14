module

public import QS.Lib.PressureInputRow3BF

/-! M205. Row 3, stage 5: `Pu` of `beforeFree d 3`. One heavy kernel check per module (the theorems of one file are checked in parallel, and two stages together
exceed 4 GB); the modules form a chain, so that they are also built one after the other. -/

@[expose] public section

namespace QS.PressureInput

open QS QS.Cert QS.PressureRowModel QS.PressureInput.Data

noncomputable section

def pu3L : OTab := some (pu3_N, pu3_T)

theorem pu3_check : eqvO (PuO 3 (pilotIns 3) bf3T) pu3L = true := by decide +kernel

end

end QS.PressureInput
