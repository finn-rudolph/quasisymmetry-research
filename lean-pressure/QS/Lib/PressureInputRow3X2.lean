module

public import QS.Lib.PressureInputPilot
public import QS.Lib.PressureInputEqv
public import QS.Data.PressureInputRow3Data

/-! M205. Row 3, stage 1 (see `PressureInputRow3`): the shape of degree 2, recomputed and compared with the literal `x2L`. One heavy kernel check per module (the theorems of one file are checked in parallel, and two stages together
exceed 4 GB); the modules form a chain, so that they are also built one after the other. -/

@[expose] public section

namespace QS.PressureInput

open QS QS.Cert QS.PressureRowModel QS.PressureInput.Data

noncomputable section

/-- The literal shape of degree 2. -/
def x2L : TTab := ⟨some (x2N_N, x2N_T), some (x2L_N, x2L_T), some (x2T_N, x2T_T)⟩

theorem x2_check : eqvT (shapeO 3 (pilotIns 3) 2) x2L = true := by decide +kernel

end

end QS.PressureInput
