module

import QS.Statements.NZeroC1Row0Accept
import QS.Statements.NZeroC2Corrections135Accept
import QS.Statements.M152StaticM148Prop3Side1W1ReductionAccept
import QS.Statements.M164LineDivisionAccept

/-! Negative controls for the changes from X106. Each input is obtained from the same
data imported by the accepted certificate. -/

namespace QS

open Cert

-- A different frozen seed fails against row 0.
example : checkTableAtOne x91Alph Data.NZeroC1.bias 1 (TStar.rowTable 1) 7 Data.NZeroC1.row0 = false := by
  decide +kernel

-- Deleting the h times correction term leaves a nonzero sum.
example : checkSum Data.NZeroC2Corrections135.sum0.tail = false := by decide +kernel

-- Installing the normalized target at the root loses homogeneity at the normalize step.
open Cert.Data.M152StaticM148Prop3Side1W1Reduction in
example : Branch.check { cert with target := some target } = false := by decide +kernel

-- Deleting the actual step 3 norm breaks the step 4 polynomial identity.
example : checkSum Data.M164LineDivision.sum0.tail = false := by decide +kernel

end QS
