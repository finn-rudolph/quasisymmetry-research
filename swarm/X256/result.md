# X256 · Integration with X227

**Cluster pin** `54e6a2be5cfeb37aa89590e8a7b7d88b787af486`. The [polar proof](result_1.md) is unchanged.

**44 → 1** X227 end modules depend on `TransverseInvPath`. I moved only
the `Path` structure verbatim to [TransverseInvPathBase](../../lean-pressure/QS/Proofs/TransverseInvPathBase.lean).
`TransverseInvRoot` imports the base and the lift definitions directly.
`TransverseEndFastLead` needs neither path module. `TransverseEndFastGlobal`
and `TransverseInvTests` import the proofs where they use `Path.at_end`.
The final wiring, calculations, generators and frozen files are unchanged.

[Local checks](checks_2.txt) passed for the base, Root, Path and FastLead.
`Path.polar_rows`, `Path.compact`, the root and fast leading lemmas use only
the standard axioms. The place proofs retain `Fast.Projective.curves` and
`Path.no_other`, `iso_limit`, `fast_center`, `fast_grading`. No new GAPs or obligations.

**Pending for ORCH** on the pin above, use [X227’s targeted commands](../X227/cluster/README.md#exact-targeted-checks)
in the cached pressure project. Build `QS.Proofs.TransverseEndFastGlobal`
and `QS.Proofs.TransverseEndForceLast`, then `QS.Proofs.TransverseInvTests`.
Check axioms of `Path.zero_bounds`, `bounded_decay`, `fast_test`, `linear_test`
and `lift_test`. I left these builds and the JOBS register to integration.
