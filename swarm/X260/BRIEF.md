# Lean proof lane X260 · Coefficient bounds in the slow branch of 28

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X260`.

## Assignment

For [statement 28](../../lean-pressure/statements/IndependentClockExclusion.md)
prove the common support bounds needed by the five slow comparisons in
[Projection](../../lean-pressure/QS/Proofs/IndependentClockExclusionProjection.lean).
Use [X255's application and checked example](../X255/result.md#consumer),
[X214's support argument](../X214/slow.md#logarithms-and-support),
[the review, points 4 and 5](../X214/REVIEW_1.md#what-the-follow-up-must-prove)
and their mathematical sources, especially [X161](../X161/matrix.md).
Use the frozen dependencies as stated.

First target the exclusion of negative powers at positive Z degree for
the actual unknowns. Keep both places and the logarithmic terms. Check
which lower bounds are available before multiplying or truncating series.
Include the order-zero and zero-spin cases as far as possible. Look for
a shared proof using the existing minors. Test the result on a real
`ChartAt` input early and identify precisely what the two column proofs
and three subsequent comparisons can use. A shorter proof is welcome.

Use new modules beginning `QS/Lib/IndependentClockSupport` or
`QS/Proofs/IndependentClockSupport`. Leave the five consumers to follow-up
work. Preserve frozen files, existing generators, ordinary branch and
witnesses. All small proofs in scope are allowed. Follow the pressure
guide for targeted builds and axiom checks. Flag mathematical problems
promptly. Commit named files and sync the lane.
