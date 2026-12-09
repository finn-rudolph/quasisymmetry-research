module

import QS.Defs.TStarRows8
import QS.Statements.EightRowsAreFour
import QS.Statements.CertA2
import QS.Statements.CertA4

/-! X97 light review: the selectors pick what the docstrings say (run as a scratch file, not part of `QS/`). -/

open QS.TStar

example : rowTable8 4 = QS.Cert.A1.R4_H13 := rfl
example : rowTable8 5 = Data.R5_H22 := rfl
example : rowTable8 6 = Data.R6_H31 := rfl
example : rowTable8 7 = Data.R7_H40 := rfl
example : rowTable8 0 = Data.R0_Xi := rfl
example : rowTable8 1 = Data.R1_W12 := rfl
example : rowTable8 2 = Data.R2_W21 := rfl
example : rowTable8 3 = Data.R3_H04 := rfl
example (k : Constants ℂ) (j : Fin 4) : row8 k (Fin.castAdd 4 j) = row k j := by
  simp [row8, row, rowTable8]
example (k : Constants ℂ) : theoremAGenerators k 4 = D k (row k 1) := rfl
example (k : Constants ℂ) : theoremAGenerators k 5 = D k (row k 2) := rfl
example (k : Constants ℂ) : theoremAGenerators k 3 = row k 3 := rfl
example : UpperSeed.coefficients 1 4 = UpperSeed.coef2_4 := rfl
example : UpperSeed.coefficients 1 5 = ⟨1, []⟩ := rfl
example : UpperSeed.coefficients 2 5 = UpperSeed.coef3_5 := rfl
example : UpperSeed.coefficients 3 0 = UpperSeed.coef4_0 := rfl

#print axioms QS.EightRowsAreFour
#print QS.CertA2
#print QS.CertA4
#print QS.EightRowsAreFour
