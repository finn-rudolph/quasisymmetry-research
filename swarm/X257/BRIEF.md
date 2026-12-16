# Lean proof lane X257 · Shared disk rows on the clock curve

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X257`. Leave the vacuum project intact.

## Assignment

For [statement 25](../../lean-pressure/statements/ClockCurveExclusion.md),
prove the shared row identifications needed by
[X241’s nine calculations](../X241/certificates.md). Start with
[the referee’s common calculation](../X241/REVIEW_1.md#shared-work-still-to-certify).
Read the qualification for A, the shorter calculation for C and the
sources and existing input identifications cited there.

Prioritize one usable identification of the raw C₄₂ row from the actual
Taylor data. Check it against a specific consumer. Next address the Q₄
row if needed. Avoid separate versions for each speed or sign. Preserve
the distinction between the equations at a center and identities on
an interval. Show how a later lane should specialize the result.
If there is a simpler way to supply the same consumers, take it.

All small proofs within scope are allowed. Add modules beginning
`QS/Lib/ClockDiskInput` or `QS/Proofs/ClockDiskInput`. Keep new large
checks separate from their applications. Preserve the existing
consumers, frozen files, generators and witnesses. Report the exact
scope, tests, any remaining obligations and where the result will be
used in A–D. Use targeted cached builds and axiom checks under the
pressure guide. Commit named files and sync the lane.
