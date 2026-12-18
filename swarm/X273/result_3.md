# X273 · Shared input for the mixed profiles of statement 25

**PAUSED at ORCH's 22:28 request.** No mathematical GAP identified.
The two original admissions in ClockMixedPoleProjection are still open.
No new admission or change to a frozen statement. All checks reported
here are internal.

| Target in `QS.ClockCurve.Curve.Mixed.Jet` | Checked reduction in `QS.ClockProfile.Kind` | Pending closed inputs |
|---|---|---|
| `exclude_fast` | `fast_exclusion` | `fast_agrees`, `fast_cached`, X274's `fast_projection` |
| `exclude_linear` | `linear_exclusion` | `linear_agrees`, `linear_cached`, X274's `linear_projection` |

## What changed

The [initial proof](result_1.md) uses weighted column operations and
specialization at both exceptional roots in place of six determinant
expansions. It applies without restriction on the first amplitude or
the choice of quadratic embedding. The [pivot diagnosis](result_2.md)
reproduced a depth problem on nested reads. Job 33341965 then ran out
of memory at 256 GiB during the complete profile checks. ORCH retried
the same direct comparison in 33346602 at 768 GiB. X274's 33342434
also exhausted 768 GiB while testing the modular grids with inputs
taken directly from the recurrence. Neither memory failure supplies
an arithmetic verdict.

Combining all the checks into one decision would still contain the
failed 768 GiB computation. Instead [Identity](../../lean-pressure/QS/Proofs/ClockProfileIdentity.lean)
asks the kernel once per profile for the pivot identities and literal
equality of the seven projected polynomials to [the shared inputs](../../lean-pressure/QS/Data/ClockProfileShared.lean).
The [generator](../../lean-pressure/gen/clock_profile_shared.py) uses
the X242 formulas and the integral basis (1,G), with one denominator
per row. X242's post-substitution R position stores τ, which occupies
E in Lean. Terms are sorted in the order of Mon.key. There are 597
terms per profile, 347364 bytes together. Keeping these seven rows
allows both applications to skip the recurrence and avoids storing
22 multiples, a matrix of integral coefficients or a matrix of residues.
The only other generated file in this lane is the short column plans
from the first report. The [register rows](REGISTER.md) give the
commands and hashes.

[Shared](../../lean-pressure/QS/Lib/ClockProfileShared.lean) proves
that equality of the seven polynomials implies equality of the 22
multiples, using the original multipliers and selection function.
[Reuse](../../lean-pressure/QS/Lib/ClockProfileReuse.lean) then
transports all of [the cached checks](../../lean-pressure/QS/Proofs/ClockProfileCached.lean)
back to the original `s.Checked`. The same equality supplies X274's
input `s.row = s.cachedRow`. The original matrix, its minors, the
column operation, and the proof of soundness are unchanged.

## Targeted verification

* `SW_MEM_GB=2 swarm/sw run X273 lean-pressure/gen/clock_profile_shared.py`
  completed. ORCH registered the checked digest at `11e29d2`.
* `SW_MEM_GB=5 swarm/sw lean-pressure X273 lake build QS.Lib.ClockProfileShared`
  passed at `884026f`. X274 accepted this exact input.
* `SW_MEM_GB=5 swarm/sw lean-pressure X273 lake build QS.Lib.ClockProfileReuse`
  passed with the sources at `47f5d04`. The [application test](SharedShape.lean)
  passed with `SW_MEM_GB=5 swarm/sw lean-pressure X273 lake lean ../swarm/X273/SharedShape.lean`.
  It uses X274's new conditional theorem signatures at both targets.
  [Axiom queries](sharedshape.txt) for `row_eq_cached`, `Agrees.checked`
  and `Agrees.apply_both` contained just the three standard axioms.
  The original [core queries](core.txt) still apply to unchanged modules.
* A local interpreter probe of the 44 recombinations and 24 degree
  plans together timed out after 300 s with no verdict. It supplied
  no proof. ORCH owns [the kernel run](cluster/README.md#shared) at
  `47f5d04` as **33358756**, with the common input checked separately
  from the two downstream applications. X274's new modular run is
  **33358497**. Both are pending at handoff. No local run remains.

## On resumption

Check both shared results even if the old direct comparison passed.
On the combined tree with X274's conditional projections, use the
matching Lake artifacts and run from `lean-pressure/`

```sh
lake build QS.Proofs.ClockProfileCached QS.Proofs.ClockProfileIdentity QS.Lib.ClockSylvesterApplication &&
lake env lean --stdin < ../swarm/X273/joint.in
```

[The joint test](joint.in) uses the concrete proof names. Its closed
version awaits the jobs. Apply the same two terms to the original
admissions and check their axioms and four callers. Retire the redundant
old direct evaluation after its replacement passes, preserving the
`fast_checked` and `linear_checked` conclusions via `Agrees.checked`.
A measured failure on the shared identity would leave a specific
obligation to identify the seven polynomials from the recurrence.
The modular tests and degree checks would still have independent value.
