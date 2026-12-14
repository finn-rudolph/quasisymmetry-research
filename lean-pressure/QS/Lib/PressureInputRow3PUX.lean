module

public import QS.Lib.PressureInputRow3X3
public import QS.Data.PressureInputRow3DataW

/-! M205. Row 3, stage 7: `W` of the shape of degree 3. One heavy kernel check per module (the theorems of one file are checked in parallel, and two stages together
exceed 4 GB); the modules form a chain, so that they are also built one after the other. -/

@[expose] public section

namespace QS.PressureInput

open QS QS.Cert QS.PressureRowModel QS.PressureInput.Data

noncomputable section

/-- The literal `W` of the shape of degree 3. -/
def wxL : TTab := ⟨some (wxN_N, wxN_T), some (wxL_N, wxL_T), some (wxT_N, wxT_T)⟩

theorem wx_check : eqvT (WO 3 (pilotIns 3) x3T) wxL = true := by decide +kernel

end

end QS.PressureInput
