module

public import QS.Lib.PressureInputRow3T

/-! M205. Row 3, stage 9: `Pv` of the shape of degree 3 (from `wxL`), and the terminal polynomial of row 3 (`term3T`). One heavy kernel check per module (the theorems of one file are checked in parallel, and two stages together
exceed 4 GB); the modules form a chain, so that they are also built one after the other. -/

@[expose] public section

namespace QS.PressureInput

open QS QS.Cert QS.PressureRowModel QS.PressureInput.Data

noncomputable section

def pvxL : OTab := some (pvx_N, pvx_T)

theorem pvx_check : eqvO (PvOf 3 (pilotIns 3) wxL x3T) pvxL = true := by decide +kernel

/-- The terminal polynomial of row 3. -/
def term3T : OTab := termOf 3 puxL pvxL 3

end

end QS.PressureInput
