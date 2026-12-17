STATUS 07:03 | now: CLUSTER REQUEST rows 58c7a77 | since last: Q2 C32 Q3 pilots pass, reused X299 | next: contraction and places

ORCH, please run the cached pressure build at 58c7a77, one CPU, 32 GB, 1 h,
`lake build QS.Proofs.HalfSpeedExampleRows` and return matching cache.
This is one direct six-row substitution using the existing pivots. It
creates no new tables. Local pilot through Q3 took 4.6 s for C32 and Q3.
The full calculation expands roughly 130k terms before cancellations,
about 25x this pilot. I will continue independently on the root and places.
Please share X299's analytic module when ready, no generalization needed.
I removed my duplicate recurrence and will use X299 440e801.

Use X264 fullSpeed for 22(a). For 22(b) solve RawHalf.testQ3, testC42,
testQ4 in A,w,I₂ by contraction near X31. For 21 use 20 for lower
algebraicity if clean, and Curve.pole on k, 1/(k-1) and (Kx ± i n)/K.
Their pole conditions select the two signs separately by the conic
equation. Keep the same germ field.
ORCH on handoff follows AGENTS.md and swarm/ORCH/WORKING_MEM.md including
both full Lean guides and the user's current decisions.
