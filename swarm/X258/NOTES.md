STATUS 14:00 | now: aligning polynomial representatives with X242 | since last: packed Q,C changes and M2 pivot proved | next: complete order-six extraction and connect callers

Work under lean-pressure/QS/Lib/ClockMixedJet*. Lean checks via
SW_MEM_GB=5 swarm/sw lean-pressure X258 lake build QS.Lib.ClockMixedJetRows.
Code.read (Spin.read in Mixed.Jet) factors n²/t^d, retains all phases and weight losses.
Rows uses dimensionless z=t j.Z/n, y=j.y/t, x=j.x/(-i n), P=j.P/(i n).
Plan to reconstruct jets by matching coefficients to any solution of System.
Keep z rather than its inverse until computing H and the eight final equations.
Order 2 fixes x by the free parameter R. After Riccati solve and phase adjustment
the change in P equals m times the change in z. Use C and Q (H when m=3)
as a two by two system on the changes in z,y. At order 2 I=nI₄ affects
only M, pivot -48 before dividing by 12. It also affects C at order 3.
No split by the first amplitude. No GAP seen.

14:00. Initial compare.py trial used raw quad to solve also at four. M4 then
differed from X242 because Q3 is a residual. Although those representatives
agree on the solution locus, the matrix inputs must be identical polynomials.
Now using U² quad per X242 at every Q solve, with a proof via agreement
below m for actual solutions. Comparison rerunning. No discrepancy in
the source evidence identified. Modules through Laurent and Current build,
Pivot, Step, Eight and Projection in progress. No generated tables added.
Explicit commits of named paths succeed via Git. The sandbox blocks
swarm/sw sync X258 at index.lock, and escalation of sync failed.

No local memory work, no cluster request needed. All changes are direct proofs on existing inputs.
