module

public import QS.Defs.CertTable
public import QS.Defs.TStarSystem
public import QS.Data.NZeroC1Group0
public import QS.Data.NZeroC1Group1
public import QS.Data.NZeroC1Group2

/-! Referee probe for edit E1 (REVIEW.md): X89's order-0 rows 0, 3, 6, as stored by X106, against X91's frozen
seed tables `TStar.rowTable 0..2` with dl (variable 7) set to 1. Not a project file. -/

namespace QS.Cert

/-- `checkTable` with variable `j` set to `1`: digit `j` of every decoded code is removed before the sum. -/
noncomputable def checkTableAtOne (alph : List (ℕ × Bool)) (s : ℕ) (c : ℤ) (T : TStar.TermTable) (j : ℕ)
    (P : CPoly) : Bool :=
  Option.rec (motive := fun _ => Bool) false
    (fun ps => isNil (addP (sumAll (ps.map fun q => q.map fun t =>
        (t.1, Nat.sub t.2 (Nat.mul (Nat.mod (Nat.div t.2 (Nat.pow 256 j)) 256) (Nat.pow 256 j))))) (negP P)))
    (tableTerms alph s c T.chunks)

example : checkTableAtOne x91Alph Data.NZeroC1.bias 1 (TStar.rowTable 0) 7 Data.NZeroC1.row0 = true := by
  decide +kernel

example : checkTableAtOne x91Alph Data.NZeroC1.bias 1 (TStar.rowTable 1) 7 Data.NZeroC1.row3 = true := by
  decide +kernel

example : checkTableAtOne x91Alph Data.NZeroC1.bias 1 (TStar.rowTable 2) 7 Data.NZeroC1.row6 = true := by
  decide +kernel

/-- Negative control: the dl-symbolic table does not equal the dl = 1 row without the specialization. -/
example : checkTable x91Alph Data.NZeroC1.bias 1 (TStar.rowTable 0) Data.NZeroC1.row0 = false := by
  decide +kernel

end QS.Cert
