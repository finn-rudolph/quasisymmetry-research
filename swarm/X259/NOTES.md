STATUS 14:07 | now: checking both roots | since last: both proofs compile, no gap | next: organize proof modules and run final targeted checks

Read the 13:42, 14:00 and 14:03 inbox items. No memory engineering,
no artificial size limits, no new data or generated families, no cluster
work. The updated size policy affects no shared dependencies. Small
direct checks on the two full rows are part of the proof. I will group
related lemmas by mathematical input before the final build.

`AlgFastConicFinish.faces` (namespace `QS.Conic20`, lemma `faces`)
and `finite_choice` prove both targets. The latter does not require the
conic equations. The first build of `QS.Proofs.AlgFastBranchPoleTests`
passed. The old nine unassigned tests are still admitted. I have since
made the unused angular hypothesis explicit with `clear g`.

The two normalizations use the same differential core argument. Work
over the fraction field of the maximal differential ideal inside the
given centre. Apply `Shell.ten_jets` to the principal system there. For
the moving angular case refine the place at that prime so the p chart
is valid, then repeat with the largest of the five normal coordinates.
Use `Normal.angular_rank` there. Specialize the other cones and the
stationary equations back to the original residue field. The short
stationary proof uses the factored radial equation and the quartic.

Git writes need the separately allowed Git command in this sandbox.
I commit named paths before calling `swarm/sw sync X259` which refreshes
the timestamp but cannot write Git metadata itself.
