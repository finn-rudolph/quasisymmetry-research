# Lean proof lane X298 · the definite physical example for 30

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X298`.

## Assignment

Prove [30’s witness](../../lean-pressure/QS/Statements/DefiniteCircle_witness.lean).
Read [the English specification](../../lean-pressure/statements/DefiniteCircle.md#witnesses),
[X165’s construction](../X165/rough.md#construction),
[X181’s checks](../X181/REVIEW.md#witnesses) and the existing
[force-free example](../../lean-pressure/QS/Proofs/ForceFreeProfile_witness.lean).
Look for direct reuse of the filling, rotation, scaling and
Hessian arguments. Check the specified domain and levels, both
orientations and all constant pressures. Use the actual frozen
field and flux in all three assertions.

Use new modules beginning `QS.Lib.DefiniteExample` or
`QS.Proofs.DefiniteExample` and the proof stub
`QS.Proofs.DefiniteCircle_witness`. Leave the old examples intact.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
