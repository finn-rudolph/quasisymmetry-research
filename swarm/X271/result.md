# X271 · PAUSED at the orchestrator's request

No GAP found. No proposed change to a frozen statement. The shared
revision for X272 is `d5532f1`. See [the interface](INTERFACE.md)
and [the two registered inputs](REGISTER.md). The proofs in
[StarTests](../../lean-pressure/QS/Proofs/AlgFastBranchStarTests.lean)
use named open lemmas. Neither root is complete.

| Statement of 20 | Closed argument | Remaining named lemmas |
|---|---|---|
| `Path.axis_products` | `Path.star_axes` including all five axis cases | `Compute.direct_pending`, `Path.n_reduced_pending` |
| `Path.mixed_products` | `Path.star_constraints` including the guarded pole condition | Both preceding lemmas and `Constraints.products_pending` |

These three interface lemmas are new. No inherited admission is
needed for the conditional proofs. The existing `TiltCurve.quadratic`
in the same module is unrelated and untouched.

## What remains

1. ORCH submitted the unsplit [direct check](../../lean-pressure/QS/Proofs/AlgStarDirect.lean)
   at `d5f10ec` as job 33341256 with 256 GiB and four hours. Its inputs
   are unchanged. The command in a cached pressure workspace is
   `LEAN_NUM_THREADS=1 lake build QS.Proofs.AlgStarDirect`. Check
   `#print axioms QS.ParticularAlg.Fast.Branch.Signed.StarSeries.Compute.direct`.
   No result received at pause. The local proof of the reduced check
   through degree four does not decide the full assertion. On success
   import AlgStarDirect in AlgStarTests, remove `Compute.direct_pending`
   and use `Compute.direct` in AlgStarTests and the two assigned proofs.
   Make the import public if the shared file uses that theorem directly.
2. X276 is to prove the nonzero scalar comparison with the actual
   `p.nSeries`. This is the only part of the differentiated N law here
   conditional on the normalization. Import AlgStarN in AlgStarApplication
   and replace `Path.n_reduced_pending` with `Path.n_reduced`.
3. X275 is to prove the two mixed products from the 24 rows and guarded
   extra row. Import AlgStarMixed in AlgStarTests and replace
   `Constraints.products_pending` with `Constraints.products`.
   Both external signatures and their first tests are recorded in
   [the handoff](INTERFACE.md) and [notes](NOTES.md).

Use public imports for lemmas called from the shared file. Recheck
both roots after integrating these inputs. The temporary names avoid
collisions with the other lanes.

## Route and guards

* The actual germs enter at [AlgStarPath](../../lean-pressure/QS/Proofs/AlgStarPath.lean).
  The full mixed pressure band in MTest.tilt is checked including
  the correction proportional to xY. The discarded part uses slot
  19 equal to zero and the inverse relation for n. The identity
  `4*p.φ W+3*p.sectionInput.M=0` yields the logarithmic M law. If X,
  Y and V are all nonzero the scalar of the pole element vanishes
  by the cW identity, so M vanishes. No weaker guard is assumed.
* The common argument uses powers 2 and 4 of the rate-one parameter
  for the five slots, corresponding to 1 and 2 in X158. The integer
  recurrence produces a candidate through degree 22. Its computation
  is separate from checking the six field equations, two transported
  equations and pressure pivot. In [AlgStarCompare](../../lean-pressure/QS/Proofs/AlgStarCompare.lean)
  a first difference of the field jets is possible only at 2 or 4.
  The fourth pressure coefficient fixes the remaining b variation.
  The logarithmic law for M determines the pressure residual with
  the twelfth coefficient free, because the comparison series and
  the actual series agree there. The differentiated equation for
  N is used as is, without solving for the tenth coefficient.
* [AlgStarAxes](../../lean-pressure/QS/Proofs/AlgStarAxes.lean)
  replaces the normalized Gröbner calculations by ten homogeneous
  identities with 251 multiplier terms. Each certificate uses only
  the indicated nonzero coordinate, cleared by a power. At Y=0,
  X nonzero we solve B first. At X=0, Y nonzero we prove the fourth
  power, then use its vanishing base in both discriminant products.
  The other three cases use B, V or no unit respectively. Lean checks
  every restricted identity on the original integer rows.
* For 13 use `StarSeries.Input.tests` in AlgStarTests and the two
  identities in AlgStarM. The latter hold over commutative rings.
  At the secondary points reuse `Path.section_jets`, `section_flow`,
  `section_pressure` and `section_m` without any star hypothesis.
  `section_n` needs the N comparison and `1+χ u.t₀ ≠ 0`. Verify
  those separately there. Neither the star centre nor the linearized
  matrix at it is asserted at the secondary points.

## Checks

The targeted pressure build and [axiom transcript](axioms.txt)
cover the two roots and the conditional lemmas. The latter use only
the standard axioms. The roots and `Input.tests` also report
`sorryAx` for the open interfaces listed above. These checks do not
build the separate pending direct calculation. The orchestrator owns
that run and requested a pause in [INBOX](INBOX.md) at 19:28 EST.
