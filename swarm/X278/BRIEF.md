# Lean proof lane X278 · The moving vertical line for 20 and 13

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X278`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
prove `Vertical.line` in
[the pole tests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean).
See [X153 V](../X153/directions.md#pure-vertical-directions-v),
[the review](../X223/REVIEW.md), [X259’s conic argument](../X259/result.md)
and [the vertical minor](../../lean-pressure/QS/Lib/IndependentClockDimensionVertical.lean).
[The handoff for 13](../X267/result.md#for-the-other-direction-tests)
and [X226’s review](../X226/REVIEW.md) identify a related test in
`Path.no_other`.

Prefer a shared argument which also proves the moving vertical exclusion
needed for [13](../../lean-pressure/statements/TransverseKernelRigidity.md).
Give that specialization as its own lemma if feasible. Check carefully
that any derivation of the residue identities is legitimate. Keep clear
of assumptions available only after `no_other`.

Use new modules beginning `QS.Proofs.AlgVerticalLine`,
`QS.Lib.AlgVerticalLine` or `QS.Proofs.TransverseVerticalLine`.
Only edit the assigned lemma and imports in the pole tests. Leave the
fixed ratio and pure beta direction to separate work. Relay useful
interfaces and needs for shared modules through ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
