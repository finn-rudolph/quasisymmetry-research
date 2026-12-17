# Lean proof lane X307 · exceptional directions in 13

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X307`.

## Assignment

Prove `QS.RankTransverse.V.Path.no_other` in
[TransverseInvPath](../../lean-pressure/QS/Proofs/TransverseInvPath.lean)
for [companion 13](../../lean-pressure/statements/TransverseKernelRigidity.md).
Use the alternatives of `Fast.Chart.exceptional` in
[TransverseAlgProjective](../../lean-pressure/QS/Proofs/TransverseAlgProjective.lean).
The sources are [X157](../X157/algebraic.md), [X153](../X153/directions.md)
and [X226’s review](../X226/REVIEW.md).

Use the existing arguments. Read X295 for the conic, X278, X285 and X294
for the vertical cases, X293 for pure tilt and X284 for the isolated
direction. X292 supplies the common isotropic rigidity input. See their
result files and application tests. ORCH supplies any pending modules in
your worktree. Check that the argument is independent of the later
dimension bound and that none of its inputs depends on `Path.no_other`.

First connect the five inputs of X293 in `AlgLargeTiltInputs`,
`AlgLargeTiltTest` and `TransverseLargeTiltEnd` using the proofs from
X292 and X304–X306. Check both `Path.pure_x` and `LargeTilt.exclude` in 20.
Keep the changes to these applications, `Path.no_other` and imports, with
a small helper module in `QS.Proofs.TransverseOther` if useful. Keep X292's and X272's edits to the
adjacent proofs. Preserve frozen statements and definitions. The written
route is guidance. Take a shorter mathematical route when available.
Test the affected modules and inspect the axiom reports for
`Path.no_other` and `Path.principal_direction`. Report inherited
obligations separately from anything new. No new data is expected.
