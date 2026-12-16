# X228 · Pressure companion 21, affine pole tests

## affine

Use X228 at `4ab8ae01eba41745629139ce6e314423059ebc2a`.
Request the cached pinned pressure build with **2 cores, 32 GiB,
45 minutes** preemptible. A single Lean thread suffices. From the
checkout root run

```sh
cd lean-pressure &&
export LEAN_NUM_THREADS=1 &&
lake build QS.Proofs.PlaceAffineChecks QS.Proofs.ParticularPlaceTilts QS.Proofs.ParticularPlaces QS.Tests.ParticularInterfaces &&
lake lean ../swarm/X228/Axioms.lean
```

If only the package is staged, copy the committed [axiom file](../Axioms.lean)
into `lean-pressure/scratch/X228Axioms.lean` and use
`lake lean scratch/X228Axioms.lean` instead. Please return exit status,
stripped build and axiom logs, peak memory, elapsed and CPU times under
`../out/X228/affine/`. Preserve the incremental cache.

The local direct build of `QS.Proofs.PlaceAffineChecks` reached the 5 GiB
scope limit and the launcher exited 137. No attempt to split the check.
All imports, three integer Bézout identities and the two special Q₁/C₁
calculations built locally. The downstream Lean applications passed a
scratch elaboration with only the three table comparisons omitted.
The request tests those comparisons in the actual package and checks
the roots. A failure at a named comparison means we must investigate its
coefficient list. A resource limit leaves the test unfinished.

Expect only the three standard axioms for both `Affine.*.exclude` and
`Orbit.{double_test,linear_test}`. The downstream `no_linear` and
`QS.ParticularPlaces.proof` inherit unrelated open obligations.
Do not run a full package audit or comparator for this job.
