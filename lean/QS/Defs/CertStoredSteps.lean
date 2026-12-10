module

public import QS.Defs.CertBranch

/-! Closed obligations for a pivot in a mixed branch/elimination transcript. The source
reader strips powers of known units after substitution. Form 5 supplies the substitution,
unit-product resolution and comparison. -/

@[expose] public section

namespace QS.Cert.Branch

noncomputable section

/-- The source equation, positive comparison scale, removed unit and stored output. -/
abbrev PivotRow := CPoly × ℕ × UnitProduct × CPoly

/-- Compare a cleared pivot image against the original reader's stripped row. -/
def checkPivotRow (st : State) (j : ℕ) (D b : CPoly) (row : PivotRow) : Bool :=
  (do
    let p ← pivotForm j D b row.1
    let a ← st.unitValue row.2.2.1
    return checkCombination row.2.1 p [(a, row.2.2.2)]).getD false

end

end QS.Cert.Branch
