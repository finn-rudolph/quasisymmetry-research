STATUS 13:37 | now: coefficient variation | since last: packed term normalization checked on Q,C,M | next: solve with C and Q or H, verify I₄ pivot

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
