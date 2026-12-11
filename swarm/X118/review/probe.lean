import QS.Statements.NZeroC1Row3Accept
import QS.Statements.M152StaticM148Prop3Side2W2ReductionAccept
import QS.Statements.M164Q41AtFiveAccept

/-! Referee probes (X118 light re-review): each parameter of a revised statement matters. -/

namespace QS
open Cert

-- E1: setting hF (variable 8) instead of dl (variable 7) to one fails.
example : checkTableAtOne x91Alph Data.NZeroC1.bias 1 (TStar.rowTable 1) 8 Data.NZeroC1.row3 = false := by
  decide +kernel

-- E1: the scale conjunct is not automatic: row 3's denominator against seed 0's scale fails.
example : (Data.NZeroC1.den3 : ℚ) * (TStar.rowTable 0).scale ≠ 1 := by
  norm_num [Data.NZeroC1.den3, TStar.rowTable, TStar.Data.R0_Xi]

-- Prop 3: specializing v (variable 3) instead of a (variable 1) does not give the printed target.
open Cert.Data.M152StaticM148Prop3Side2W2Reduction in
example : (Branch.atOne 3 rootTarget == target) = false := by decide +kernel

-- E5: claiming v-degree 7 for q41 at r = 5 fails (the stored degree 8 is exact).
example : lineAtFive Data.M164LineDivision.q41 7 117090658049956356604583284310016
    Data.M164LineGCD.cert0.P2 = false := by decide +kernel

end QS
