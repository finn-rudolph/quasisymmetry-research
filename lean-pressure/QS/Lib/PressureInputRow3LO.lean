module

public import QS.Lib.PressureInputRow3EU

/-! M205. Row 3, stage 3: the longitudinal correction `a` of `beforeFree d 3`. One heavy kernel check per module (the theorems of one file are checked in parallel, and two stages together
exceed 4 GB); the modules form a chain, so that they are also built one after the other. -/

@[expose] public section

namespace QS.PressureInput

open QS QS.Cert QS.PressureRowModel QS.PressureInput.Data

noncomputable section

def aL : OTab := some (a3_N, a3_T)

theorem a_check :
    eqvO (mulR B (pilotIns 3).k2i (hcO 3 (longO 3 (pilotIns 3) ⟨x2L.N, x2L.L, subO x2L.T ttL⟩))) aL = true := by
  decide +kernel

end

end QS.PressureInput
