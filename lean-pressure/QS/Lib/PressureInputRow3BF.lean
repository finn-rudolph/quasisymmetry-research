module

public import QS.Lib.PressureInputRow3LO

/-! M205. Row 3, stage 4: the Jacobian correction `b` of `beforeFree d 3`, and `beforeFree d 3` itself (`bf3T`). One heavy kernel check per module (the theorems of one file are checked in parallel, and two stages together
exceed 4 GB); the modules form a chain, so that they are also built one after the other. -/

@[expose] public section

namespace QS.PressureInput

open QS QS.Cert QS.PressureRowModel QS.PressureInput.Data

noncomputable section

def bL : OTab := some (b3_N, b3_T)

theorem b_check :
    eqvO (mulR B (pilotIns 3).k (intVO (Nat.factorial 3)
      (hcO (3 - 1) (jacO (3 - 1) (pilotIns 3) ⟨addO x2L.N aL, x2L.L, subO x2L.T ttL⟩)))) bL = true := by
  decide +kernel

/-- `beforeFree d 3` of the shape of degree 2. -/
def bf3T : TTab := ⟨addO x2L.N aL, subO x2L.L bL, subO x2L.T ttL⟩

end

end QS.PressureInput
