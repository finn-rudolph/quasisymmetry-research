# X272 · Normalized section through F in 13

**Proved** [Path.fast_center](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L113)
at `dcdac29`. Lean reports only `propext`, `Classical.choice` and
`Quot.sound`. No new or inherited admissions remain in this theorem.
No GAP found. No frozen files or statements changed. In the shared
file the edit is one import and the assigned proof. The separate
transcendence hypothesis `hg` is unused once the orbit bound and axis
are available. No change to the statement proposed.

## Route

1. [from_tests](../../lean-pressure/QS/Proofs/TransverseCenterPressure.lean)
   takes the principal axis to the signed chart on eight coordinates.
   The real field comparison gives the dimension bound from the orbit
   hypothesis. The saddle selection and graph construction reuse the
   general lemmas from 20. The corrected Q, C and M rows give the chart
   laws. Multiplying the auxiliary pole term by c forces its constant
   multiplier to vanish on the moving mixed branch without dividing by it.
2. [Signed.source_zero](../../lean-pressure/QS/Proofs/TransverseCenterResidual.lean)
   applies X280's `Signed.seventh` to both signs. X276's
   `StarSeries.n_exact` identifies this series with 3/4 of the common
   N residual. This gives N = 0 in 13 even at the resonance. The
   [product proof](../../lean-pressure/QS/Proofs/TransverseCenterProducts.lean)
   passes just the required laws to X271's `Input.tests`. This yields
   both mixed products and all five axis tests. At `dcdac29` I removed
   the superseded axis calculation through order eight after verifying
   the shared proof. The tilt crossing uses X281's
   [H1 projection](../../lean-pressure/QS/Proofs/TransverseCenterProjection.lean).
3. The middle contradiction uses pressure alone through the sixth and
   seventh slots. At the right site the zero-tilt cubic also follows
   from M alone. For nonzero tilt [six even slots](../../lean-pressure/QS/Proofs/TransverseCenterSolver.lean)
   and the stronger equation N = 0 reduce the contradiction to
   [two univariate polynomials](../../lean-pressure/QS/Proofs/TransverseCenterResultant.lean).
   The exceptional pivot is covered separately. The shared solver retains
   the free M coefficient at index ten.
4. [normalize](../../lean-pressure/QS/Proofs/TransverseCenterGraph.lean)
   works in the completed graph ring at F. The logarithmic generators
   have rates 2, 1 and 3. Specializing the finite coefficient algebra
   preserves the first nonzero angular coefficient at rate 1 or 3.
   [Map.center](../../lean-pressure/QS/Proofs/TransverseCenterMap.lean)
   gives the real algebra map, fixes J and extends the Euler identity
   via the denominator 1−X/p restricting to 1. No separate ramified
   parametrization is required.

## Verification and integration

The [commands, inputs and axiom lists](axioms.txt) cover the five
targeted modules, including `TransverseInvPath`, both direct consumers
and `TransverseKernelRigidity`. The final cached build passed (9411
Lake jobs). The full proof of 13 still reports `sorryAx` on this branch.
The moving argument here inherits `Fast.Projective.curves`,
`Path.no_other`, `Path.iso_limit` and `Path.fast_grading` from outside
this lane. The constant case and all tested center lemmas use only
standard axioms. Keep the other lanes' proofs during integration.

For X286 use [Right.Compute.direct](../../lean-pressure/QS/Proofs/TransverseCenterRightDirect.lean)
at `4cf858b` with cache 33426199. The identical statement applies at
`AlgFastBranchSecondary` in 20. The private convolution identity from
X309 reduces the index before lookup and preserves the carry checks.
The new build used 251.10 s wall, 196.88 s user, 6.95 s system and
6355696 KiB largest process RSS. The batch peak was 10388368 KiB.
The [old build](local.txt) used 2780.57 s wall and 219311780 KiB process
peak. Nodes and input grouping differed. X286's own use of the
differentiated N law must retain the resonance. See [handoff](NOTES.md#17-dec--integration-with-x286).

No new generated data. The shared AlgStar inputs supply the signed
forms and residual rows. The axis and mixed files contain the final
multipliers for the common identities, including the two mixed systems
of sizes 503 and 2165. They avoid solving those systems again and are
used in both 13 and 20. No independent table of trial jets is needed.
