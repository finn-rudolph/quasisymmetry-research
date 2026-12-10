STATUS 19:44 | now: lean/check.sh running; result.md | since last: Opus took over; IsGerm_witness proved by 96-term block checks (1.55 GB peak, 116 s, fits the 4 GB cap; the earlier whole-row attempt was the one killed) | next: check.sh pass, result.md, commit, sync

Sources and guard choices are in BRIEF.md and M176 REVIEW §2. Only the route under (P3) is in scope.
NoSurfaceOfLeaves takes the immediate case results, including the frozen TConstCurv. The proof of
NoTransversalTX uses PlaceLeaf, G1 and G2. The zero-constant orbit is a control for G2.

The single-pass orbit proof attempted exact rational evaluation of up to 9424 monomials at once.
Keep the frozen input and the full germ predicate. Use small block equalities or eliminate
monomials with a zero scalar factor before summing. The cap applies to the whole scope.
