# Lean proof lane X282 · The two leading comparisons for 25

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X282`.

## Assignment

For [25](../../lean-pressure/statements/ClockCurveExclusion.md)
prove `Rates.third_projection_raw` and
`Rates.Stationary.negative_half_raw` in
[StationaryEnd](../../lean-pressure/QS/Lib/ClockEndBalanceStationaryEnd.lean).
Read the [A and B handoff](../X241/certificates.md#a-and-b--leading-third-and-first-matches),
[its referee’s qualification](../X241/REVIEW_1.md), [X152](../X152/poles.md)
and [X266’s related comparisons](../X266/result.md).
Use the two complete degree-four rows. Test the positive quarter-speed
coefficient first. Cover the bounded and divergent cases of A and the
first cosine at negative half speed in B. In particular, account for the
first pair when its residue vanishes at signed speed −3/4. The review
explains why a naive coefficient truncation can lose terms.

Use new modules beginning `QS.Lib.ClockLeadingMatch` or
`QS.Proofs.ClockLeadingMatch`. Edit only the two assigned lemmas
and imports in StationaryEnd. Verify the actual series applications
including all conditions for the finite identities.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
