# X271 proof review · Signed products at the star

**ACCEPTED at `fb229e01e6b77c39eeda547d472e449875411662`.** Both
assigned proofs for 20 and the common `StarSeries.Input.tests` are closed.
I found no new admission, inherited admission in these closures, mathematical
GAP or change to a frozen statement. I also accept the coefficient lookup
method and its reuse in X309.

## What the two proofs give

I compared [the original targets](../../lean-pressure/QS/Proofs/AlgFastBranchPaths.lean#L143),
[the applications](../../lean-pressure/QS/Proofs/AlgFastBranchStarTests.lean#L38),
[X158 §3](../X158/algebraicity.md#3-the-last-surface) and
[X223's review](../X223/REVIEW.md#six-tests-on-the-signed-boundary).
For a signed path of the actual residual over a field extending ℂ,
centred at the star, the slots are `(X,Y,B,V,A) = (x₂,y₂,s₂,t₄,a₄)`.
In particular B comes from s. The two signatures are unchanged from
`9e8329a`. They supply exactly the inputs to `Slots.choose` in
[`Path.first`](../../lean-pressure/QS/Proofs/AlgFastBranchStar.lean#L22).

- **`Path.mixed_products`** gives X⁸Y⁷ = 0 for V = 0 and X¹⁴Y² = 0
  for V, X and Y all nonzero. Only the second identity uses the pole row.
- **`Path.axis_products`** gives all five implications. For Y = 0 and
  X ≠ 0, B = V = 16A + X² = 0. For X = 0 and Y ≠ 0, the fourth power
  of 16A + Y² vanishes, and both V and 2B + Y annihilate 16V − B(B + Y).
  For X = Y = 0 the successive cases B ≠ 0, B = 0 with V ≠ 0, and
  B = V = 0 give respectively (A = 0 and 16V = B²), A = V, and 240A² = 0.

## From germs to integer identities

1. [`AlgStarPath`](../../lean-pressure/QS/Proofs/AlgStarPath.lean) supplies
   the centre and the six equations on c = ℓ = 0. The mixed correction to
   M uses the inverse frequency relation and slot 19 = 0 from the chart.
   The actual pole element satisfies 4φ(W) + 3M = 0. Under the three
   nonzero guards, x, y and 1 − t² are nonzero series. The
   [cW identity](../../lean-pressure/QS/Proofs/AlgStarImage.lean#L58)
   then kills the pole scalar, hence W and M. There is no cancellation of
   c on the section. X276's `n_normalization` gives the nonzero factor
   360/480 = 3/4. The N law needs 1 + χ(t) ≠ 0, supplied by χ(t) = 1.
2. [`Compute.direct`](../../lean-pressure/QS/Proofs/AlgStarDirect.lean)
   checks all six field components and both transported equations at
   **every** index 0 through 22, plus the degree-12 pole pivot. The solver
   merely proposes a jet. [`AlgStarRead`](../../lean-pressure/QS/Proofs/AlgStarRead.lean)
   interprets the checks with scale 420ⁿ. Equality requires both validity
   flags, and multiplication checks the base-256 exponent sums.
   [Uniqueness](../../lean-pressure/QS/Proofs/AlgStarUnique.lean) covers odd
   indices too. The five slots resolve the rates 2 and 4 except for b at
   4, where the pressure variation is −768 times the remaining difference.
3. [`Input.constraints`](../../lean-pressure/QS/Proofs/AlgStarCompare.lean)
   compares M with the candidate M − F. The pressure residual F has zero
   coefficients at 4 and 12. The former supplies the candidate pivot and
   the latter fixes the difference at resonance. Only the guarded pole
   argument sets M₁₂ to zero. The second residual is obtained by
   subtracting the **differentiated** N equations. Its diagonal factor
   at source order i is 2i − 10, so the proof never assumes N₁₀ = 0.
   Both groups of twelve rows use indices 2i for 0 ≤ i ≤ 11.
   All 24 scale factors are checked positive before cancellation.
4. [Mixed](../../lean-pressure/QS/Lib/AlgStarMixedCheck.lean) and
   [axis](../../lean-pressure/QS/Proofs/AlgStarAxes.lean) identities use
   `Cert.checkSum_sound` on the original integer rows. Each restriction
   erases only monomials killed by known zeros. Both mixed sums include
   the R₄ quotient. The second restores the h terms with the W₀ multiplier.
   Axis certificates cancel a positive integer and powers of a proved
   nonzero coordinate. The extra row is an earlier consequence, including
   16A + Y² = 0 obtained from its fourth power. The last case uses exponent
   zero. No modular rank assumption or exceptional profile is needed.

I matched all three `AlgStar` data hashes to the register and checked the
generators. With small in-memory Python checks under `swarm/sw run X271`,
I expanded the two stored formulas against X153's signed `Lift('u')` and
compared the 24 rows and 2304 W₀ to X158's `force(generate(11))` after
denominator clearing (2.51 s). All matched. Separately I decoded the
seven exponents per monomial and multiplied back over ℤ (3.20 s).
All ten axis identities with 251 multiplier terms and both mixed sums
with 71,697 and 554,185 term products matched coefficient by coefficient.
The residual scalings divide exactly. These checks supplement the Lean
evidence. The shared rows and final multipliers avoid storing trajectories
or repeating the two matrix searches of orders 503 and 2165.

## Coefficient lookup and X309

`pick_eq` is pointwise equality by zero and successor cases for an
arbitrary jet. `conv_eq` keeps the full sum over i = 0,…,n and reads
the second factor at the same n − i. Equality is of complete values,
including the carry flags. Formula induction gives `applyForm_eq`.
Both proofs rewrite the solver and the readout before `decide +kernel`.
This permits sharing reads while preserving the original propositions.

I compared the helper bodies byte for byte and reviewed
`0607579..2a6e901` for `AlgIsotropicCheck.lean`, X309's report,
`audit-inputs.sh` and `verified.txt` at `1670f69`. Only the proof and
private helpers changed under `QS/`. The six equations through 18,
pressure comparisons at 4, 10, 16, 18 and all scales are unchanged.
Job 33424912 at `2a6e901` verified `QS.Isotropic.Check.direct` with
only `propext` and `Quot.sound`. The pressure trees at `2a6e901` and
`1670f69` match. X309's seven reported axiom checks cover `rigid direct`,
the 13 application and a verbatim isolated check of `Isotropic.tilt`
for 20. The full `AlgFastBranchPoleTests` cache probe was stale elsewhere.
I reviewed that evidence without rebuilding X309.

## Verification and integration

The pressure tree matches the writer's `4639910`. I checked the X275
sources against `3cda252` (job 33343829), X276 against `5c66fb3`, and the
unsplit computation and its inputs against `a37c6df` (job **33419023**).
The pinned cluster logs agree with the reports. Keep that accepted proof.
The 768 GiB reservation, 363,757,284 K Slurm batch peak (recorded as
364 GB) and 354,304,016 KiB largest process RSS are distinct. The further
split in 33423796 is a separate measurement with no proof dependency.

I ran these two locked checks at the reviewed revision.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=4 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X271 lake build --no-build QS.Proofs.AlgStarDirect QS.Proofs.AlgStarTests QS.Proofs.AlgFastBranchStarTests
LEAN_NUM_THREADS=1 SW_MEM_GB=4 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X271 lake lean scratch/X271verified.lean
```

Lake found all targets current. All [27 axiom queries and the consumer
example](verified.txt) passed. `Compute.direct` uses only `propext` and
`Quot.sound`. Both assigned roots and `Input.tests` use those plus
`Classical.choice`. The evidence lines refer to these targeted checks.

Lean: QS.ParticularAlg.Fast.Branch.Signed.Path.mixed_products, commit fb229e01e6b77c39eeda547d472e449875411662, check passed

Lean: QS.ParticularAlg.Fast.Branch.Signed.Path.axis_products, commit fb229e01e6b77c39eeda547d472e449875411662, check passed

**Remaining scope.** No open step in either assigned proof. The warning
at line 227 belongs to X281's `TiltCurve.quadratic`. A read-only
three-way merge with `1421cfd` over `9e8329a` retained both imports and all
three proofs. X272 owns the application to 13. At secondary sites the
section laws can be reused with the stated N guard, while the centre and
linearization here are specific to the star. At integration ORCH should
add the direct comparison, `AlgStarAxes` and `gen/alg_star_axes.py` to
the [calculation index](../../lean-pressure/CALCULATIONS.md) and check
the combined revision. No package audit or comparator was run here.

For handoff retain [AGENTS.md](../../AGENTS.md), the orchestrator's
[restart instructions and user decisions](../ORCH/WORKING_MEM.md),
repository rules, full [Lean guide](../../lean/README.md) and current
[pressure guide](../../lean-pressure/README.md) on `swarm`. Keep the shared
10 GB local cap. The 256 GB cluster guideline prompts a quick assessment
only. Retain the simplest verified proof, with no file size threshold.
Refer substantially larger peaks without an easy fix to ORCH with
measurements and options before extensive optimization.
