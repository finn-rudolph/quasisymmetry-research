module

public import QS.Lib.PressureInputRow3X2

/-! M205. Row 3, stage 2: the Euler correction `t` of `beforeFree d 3` (`scalar (1/3) * degreePart (euler d X₂) 3`). One heavy kernel check per module (the theorems of one file are checked in parallel, and two stages together
exceed 4 GB); the modules form a chain, so that they are also built one after the other. -/

@[expose] public section

namespace QS.PressureInput

open QS QS.Cert QS.PressureRowModel QS.PressureInput.Data

noncomputable section

def ttL : OTab := some (tt_N, tt_T)

theorem tt_check : eqvO (mulO B (cstO 3 [(1, 0)]) (hcO 3 (eulerO 3 (pilotIns 3) x2L))) ttL = true := by
  decide +kernel

end

end QS.PressureInput
