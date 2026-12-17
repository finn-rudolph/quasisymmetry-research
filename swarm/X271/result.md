# X271 · PAUSED for the unsplit series check

No mathematical GAP found. No frozen statement changed or needs revision.
X275 and X276 are integrated at `21cf2d1`. The two assigned proofs now
have **one remaining named obligation**, `StarSeries.Compute.direct_pending`
in [AlgStarTests](../../lean-pressure/QS/Proofs/AlgStarTests.lean).
The [earlier report](result_1.md) predates these substitutions.

| Statement of 20 | Result | Verified part |
|---|---|---|
| `Path.mixed_products` | Proved except for `Compute.direct_pending` | `Path.star_constraints` and `Constraints.products`, including the guard on the extra pole equation |
| `Path.axis_products` | Proved except for `Compute.direct_pending` | `Path.star_axes`, including all ten homogeneous identities for the five cases |

The only admission in these dependencies is the temporary interface for
the cluster calculation. No inherited admission remains. The distinct
`TiltCurve.quadratic` proof belongs to X281.

## Cluster handoff

The last assertion is `(Compute.check 23 && Compute.pole) = true`.
It verifies the six signed field equations, two transported equations
and the pressure pivot with all carry guards. The verification through
degree 22 of the rate-one parameter is pending. No arithmetic failure
has been reported. The first two direct attempts exhausted 256 and
768 GiB. ORCH reports heavy paging in 33392623 at 1280 GiB.

* **Original** at `1db30a1`, job 33392623. The checkout retains this
  version of [AlgStarDirect](../../lean-pressure/QS/Proofs/AlgStarDirect.lean)
  so the matching cache can be used as is if it passes.
* **Revised proof** at `0cce7382e565135b0b33e53ef00f77898a419871`.
  ORCH submitted job 33416685 per the [request](NOTES.md) with one Lean thread, two cores,
  768 GiB and eight hours. If selected, take just
  `lean-pressure/QS/Proofs/AlgStarDirect.lean` from that commit with the
  corresponding cache. No common input, imported module, theorem name
  or statement differs. Both runs use `lake build QS.Proofs.AlgStarDirect`
  and the root
  `QS.ParticularAlg.Fast.Branch.Signed.StarSeries.Compute.direct`.

The [revised proof](reindex.txt) uses the triangular reads in a Cauchy
product. The left index i is already supplied by recursion. On the right
we read the natural number n−i by cases before evaluating the coefficient,
so that repeated calls with different nested subtractions can share the
same result. This operation is the identity by cases on the index.
Extensionality gives equality of the two convolutions. Induction on
the formula gives equality of the two substitutions, including inside
the solver. One kernel check still verifies the entire conjunction.
X273's symbolic recurrence suggested looking at the repeated coefficient
reads. No pairs, stage tables or extra equations were needed.

On the same degree-two assertion at `21cf2d1` the original took 9.11 s
wall, 7.23 s user, 2.06 s system and 2165244 KiB peak RSS. The revised
check took 5.12 s wall, 3.70 s user, 1.72 s system and 1722564 KiB.
The revised degree-four check took 6.28 s and 1867592 KiB. See the
[small trials](trials.txt) for commands, scope and measurements.
These are preliminary checks only.

Once one version passes, publicly import `QS.Proofs.AlgStarDirect` in
`AlgStarTests`, remove the named interface and use `Compute.direct` in
`AlgStarTests` and the two assigned proofs of
[AlgFastBranchStarTests](../../lean-pressure/QS/Proofs/AlgFastBranchStarTests.lean).
Rebuild the targeted roots and check their axioms with the installed
artifact. Keep the main JOBS register at integration.

## Mathematical route

1. [AlgStarPath](../../lean-pressure/QS/Proofs/AlgStarPath.lean) maps
   the actual germs to the common six series. In the full mixed M band
   the discarded terms vanish by slot 19 and the inverse relation for n.
   The pressure equation gives `4*p.φ W+3*p.sectionInput.M=0`.
   The cW identity kills the pole scalar when X, Y and V are all
   nonzero. X276's `Path.n_normalization` gives the exact factor 3/4
   in N. [Path.star_laws](../../lean-pressure/QS/Proofs/AlgStarApplication.lean)
   now proves both logarithmic laws and the guarded pole claim with
   no remaining hypotheses beyond the star and the given path.
2. [Input.constraints](../../lean-pressure/QS/Proofs/AlgStarCompare.lean)
   compares the checked candidate with the actual series. Any first
   difference of the field jets has index 2 or 4. The pressure row
   determines b at 4. M and its comparison solve the same logarithmic
   equation and agree at 12, where the residual is zero by construction.
   M itself remains free there. The differentiated equation for N leaves
   index 10 free. Thus source orders 1, 2, 5 and 6 have the intended
   rate-one indices 2, 4, 10 and 12.
3. [AlgStarAxes](../../lean-pressure/QS/Proofs/AlgStarAxes.lean)
   uses homogeneous identities in place of normalized Gröbner calculations.
   At Y=0, X nonzero we solve B first. At X=0, Y nonzero the fourth
   power gives the extra equation used by the two discriminant products.
   The remaining cases use B, V or no unit. [AlgStarMixed](../../lean-pressure/QS/Proofs/AlgStarMixed.lean)
   uses the two checked X275 identities, with the pole row only when
   all three required coordinates are nonzero.

The [two registered inputs](REGISTER.md) supply the common R and N
polynomials, the residuals and pole row consumed by both product proofs,
and 251 axis multiplier terms. The large X275 file AlgStarMixed contains
the two final sets of integer multipliers and their checks. They avoid
re-solving the systems of orders 503 and 2165 in Lean. No intermediate
matrix or trajectory is retained. The revised check introduces no data.

## Verification and integration

The [targeted build and 25 axiom reports](conditional.txt) at `21cf2d1`
used the shared lock and accepted the installed X275 and X276 artifacts.
Only the two assigned statements and `Input.tests` report `sorryAx`.
All other queried results, including `Path.star_laws`, `Path.star_axes`,
`Path.star_constraints` and `Input.tests_of_check`, use only standard
axioms. The final checkout has the same pressure sources as `21cf2d1`.
No package check or comparator was run.

* X272 at `2d499bb` can use `Input.tests` for `Signed.star_tests`.
  The audit typechecked that application with the precise shared signature.
  X292 at `3d14f22` shares unchanged field, M, variation, jet and chart
  modules. A Git comparison found no modifications of common
  AlgStar or AlgSigned modules with either consumer.
* A three-way `git merge-file -p` test of AlgFastBranchStarTests against
  X281 at `1421cfd`, base `9e8329a`, passed and retained both imports,
  the two star proofs and `AngularHOne.project` in `TiltCurve.quadratic`.
  Keep all three at integration.
* At the secondary points reuse `Path.section_jets`, `section_flow`,
  `section_pressure`, `section_m` and X276's `n_reduced` without a star
  hypothesis. `section_n` also needs `1+χ u.t₀ ≠ 0`. The centre and
  linearized matrix in the comparison are specific to the star.

All local commands ended. ORCH monitors the cluster and requested this
pause in [INBOX](INBOX.md). For orchestrator handoffs carry
[AGENTS.md](../../AGENTS.md) forward. At session start and after compaction
follow [working memory](../ORCH/WORKING_MEM.md), including the repository
rules, full Lean and pressure guides and current user decisions.
