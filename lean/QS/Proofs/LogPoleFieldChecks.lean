module

public import QS.Proofs.LogPoleFieldExpressions

public section
namespace QS.TStar.LogPole.Symbolic
open ChartCalc

theorem ea_check : Truncate.zero (rowDrop 0 4) (sub ea aLead) := by decide +kernel
theorem eb_check : Truncate.zero (rowDrop 2 4) (sub ebScaled ((t.pow 2).mul bLead)) := by
  decide +kernel
theorem ez_check : Truncate.zero zDrop (sub ezScaled traceLead) := by decide +kernel

end QS.TStar.LogPole.Symbolic
