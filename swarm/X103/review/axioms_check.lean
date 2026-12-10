module

import QS.Proofs.Hierarchy
import QS.Proofs.HierarchyCoefficients

/-! Referee check (X103): axioms of the hierarchy realization and of the two open lemmas.
Run from the worktree: `SW_MEM_GB=4 swarm/sw lean X103 lake lean ../swarm/X103/review/axioms_check.lean`. -/

#print axioms QS.Hierarchy.exists_residual_series
#print axioms QS.Hierarchy.ResidualSeries.Satisfies
#print axioms QS.Hierarchy.physicalTaylorAxis
#print axioms QS.Hierarchy.ProfileSeries.physical_normalized
#print axioms QS.Hierarchy.level_three_iff
#print axioms QS.Hierarchy.cubic_residual_half
#print axioms QS.Hierarchy.quartic_residual_half
#print axioms QS.Hierarchy.ResidualSeries.cubic_rows
#print axioms QS.Hierarchy.ResidualSeries.quartic_rows
#print axioms QS.Hierarchy.proof
#check @QS.Hierarchy.ResidualSeries.cubic_rows
#check @QS.Hierarchy.ResidualSeries.quartic_rows
