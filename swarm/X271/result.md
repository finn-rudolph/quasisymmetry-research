# X271 · Signed product tests at the star

**DONE at `4639910`.** Both assigned statements of 20 and the common
theorem for 13 and 20 are proved. No mathematical GAP, new admission,
inherited admission in these targets, or proposed frozen change.

| Target | Result |
|---|---|
| [`Path.mixed_products`](../../lean-pressure/QS/Proofs/AlgFastBranchStarTests.lean#L42) | Both products proved, with the pole equation used only when X, Y and V are nonzero |
| [`Path.axis_products`](../../lean-pressure/QS/Proofs/AlgFastBranchStarTests.lean#L46) | All five axis cases proved |
| [`StarSeries.Input.tests`](../../lean-pressure/QS/Proofs/AlgStarTests.lean) | Common conclusion from the six series, centre, flow and pressure laws |

The [verification transcript](verified.txt) gives the build, commands,
scratch source, 27 axiom reports, hashes and cluster receipt. The locked
incremental build of AlgStarDirect, AlgStarTests and AlgFastBranchStarTests
passed with the matching X262 dependencies. The two assigned proofs and
the common theorem use only `propext`, `Classical.choice` and `Quot.sound`.
The direct calculation itself uses only `propext` and `Quot.sound`.
The exact consumer signature for X272 typechecked as well.
The package check, independent review and comparator remain with ORCH.

## Proof route

1. [AlgStarPath](../../lean-pressure/QS/Proofs/AlgStarPath.lean) maps
   the actual germs of 20 to the six common series. The mixed correction
   to M uses slot 19 equal to zero and the inverse relation for n.
   The pressure equation gives `4*p.φ W+3*p.sectionInput.M=0`.
   The cW identity eliminates the pole scalar when X, Y and V are all
   nonzero. X276's `Path.n_normalization` gives the exact factor 3/4 in N.
   [Path.star_laws](../../lean-pressure/QS/Proofs/AlgStarApplication.lean)
   combines the two logarithmic laws with the guarded pole claim.
2. [AlgStarDirect](../../lean-pressure/QS/Proofs/AlgStarDirect.lean)
   checks the candidate from [the integer recurrence](../../lean-pressure/QS/Proofs/AlgStarCompute.lean)
   in all six field equations, both transported equations and the pole
   pivot through rate-one degree 22. In a product at order n, reading
   the index n−i by cases lets the kernel share lower coefficients.
   The proof shows equality for every jet and then every formula before
   reducing the single combined assertion. No table of solved jets is needed.
3. [Input.constraints](../../lean-pressure/QS/Proofs/AlgStarCompare.lean)
   compares the candidate with the actual series. Any first difference
   of field jets has index 2 or 4. The pressure row fixes the remaining
   b variation at 4. At 12 the comparison has the same coefficient
   as M because the pressure residual has zero coefficient there.
   M itself stays free. The N equation is differentiated and leaves
   index 10 free. Thus source orders 1, 2, 5 and 6 have the intended
   rate-one indices 2, 4, 10 and 12.
4. [AlgStarMixed](../../lean-pressure/QS/Proofs/AlgStarMixed.lean)
   uses X275's two combinations. The extra pole row is needed only
   under the stated nonvanishing guard. [AlgStarAxes](../../lean-pressure/QS/Proofs/AlgStarAxes.lean)
   replaces the source's normalized Gröbner calculations by homogeneous
   identities. With Y=0 and X nonzero we solve B first. With X=0 and
   Y nonzero we use the fourth power to supply the extra equation in
   both discriminant products. The other cases use B, V or no unit.

The [registered inputs](REGISTER.md) supply the signed R and N
polynomials, the residuals and pole row common to both product proofs,
and 251 axis multiplier terms. The X275 file AlgStarMixed contains
the two final sets of integer multipliers and their checks. They avoid
re-solving the systems of orders 503 and 2165 in Lean. No intermediate
matrix or trajectory is retained.

## Cluster verification

ORCH's job **33419023** passed at `a37c6df` with X262's grouped inputs.
The sources of AlgStarCompute and AlgStarDirect match `4639910`.
The original unindexed check exhausted 1280 GiB in 33392623 after two
smaller attempts. The verified version with shared coefficient reads
took 2927 seconds for AlgStarDirect. The timed build used 2974.43 s
wall, 2708.55 s user and 206.42 s system. Largest process RSS was
354304016 KiB. Slurm's batch peak was 363757284 K, reported as
364 GB in the main JOBS register. The reservation was 768 GiB.

The user approved this proof. The separate equation split in
`121be98` is a measurement only. See 33423796 at `03c97a8` in the
integration branch's [JOBS register](../../rounds/R24/JOBS.md).
Neither assigned proof depends on that run.

## Reuse and integration

* [X272 handoff via ORCH](INTERFACE.md) gives the precise import,
  source list and call `i.tests c f q` for `Signed.star_tests` in 13.
  The checked common statement has the signature X272 requested.
  At `c2973f9` its existing AlgStar and AlgSigned sources agree with
  `4639910`. X292 at `3d14f22` also has identical common modules.
* The three-way Git merge test used `9e8329a` as base, X281's
  `1421cfd` and `4639910`. It retained both imports and all three
  proofs. Preserve X281's separate `TiltCurve.quadratic` during
  integration. The warning at line 227 in this worktree refers to
  that separate lemma. It is outside both assigned dependency closures.
* At the two secondary points reuse `Path.section_jets`, `section_flow`,
  `section_pressure`, `section_m` and `n_reduced` without any star
  hypothesis. `section_n` additionally needs `1+χ u.t₀ ≠ 0`. The
  centre and linearization in the comparison are specific to the star.

Carry [AGENTS.md](../../AGENTS.md) forward. For the orchestrator at
session start and after compaction follow the restart instructions in
[working memory](../ORCH/WORKING_MEM.md), the repository rules, full
[Lean guide](../../lean/README.md), current pressure guide via
`git show swarm:lean-pressure/README.md` and all current decisions.
Keep the main JOBS register at integration. Use the shared lock and
the local 10 GB scheduling cap. There is no project file size limit.
Roughly 256 GB prompts a quick cluster memory assessment. Prefer the
simplest verified proof. For substantially larger peaks without a simple
fix report measurements and choices to ORCH before extensive optimization.
