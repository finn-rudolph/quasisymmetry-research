STATUS 19:32 | MEMORY: direct whole-row kernel reduction of the orbit exceeded the 4 GB scope (Lean exit 137) | now: splitting the exact witness check | since last: all statement signatures and the leaf witness compile | next: finish bounded row checks and lean/check.sh

Sources and guard choices are in BRIEF.md and M176 REVIEW §2. Only the route under (P3) is in scope.
NoSurfaceOfLeaves takes the immediate case results, including the frozen TConstCurv. The proof of
NoTransversalTX uses PlaceLeaf, G1 and G2. The zero-constant orbit is a control for G2.

The single-pass orbit proof attempted exact rational evaluation of up to 9424 monomials at once.
Keep the frozen input and the full germ predicate. Use small block equalities or eliminate
monomials with a zero scalar factor before summing. The cap applies to the whole scope.
