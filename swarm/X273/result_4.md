# X273 · Two mixed profiles of statement 25

**PAUSED at ORCH's 04:18 request.** No mathematical GAP identified.
No proposed change to a frozen statement or to (N). Both original
[exclusions](../../lean-pressure/QS/Lib/ClockMixedPoleProjection.lean)
now have proof terms. Neither has a completed Lean build yet. No
new admissions. ORCH owns the pending cluster job **33396145** at
`a49849e040c885da7b90c800b0d0c4403dea04af`.

| Target in `QS.ClockCurve.Curve.Mixed.Jet` | Previously verified inputs in `QS.ClockProfile.Kind` | New verification pending |
|---|---|---|
| `exclude_fast` | `fast_exclusion`, `fast_cached`, conditional `fast_projection` | `fast_steps`, `fast_agrees`, `fast_checked`, application and callers |
| `exclude_linear` | `linear_exclusion`, `linear_cached`, conditional `linear_projection` | `linear_steps`, `linear_agrees`, `linear_checked`, application and callers |

## Reason for the change

The [initial reduction](result_1.md) uses weighted column operations
and specialization at both exceptional roots. It leaves the first
amplitude unrestricted and works in both quadratic embeddings.
The [pivot diagnosis](result_2.md) and [shared input](result_3.md)
explain the two previous revisions. The direct calculation in
33346602 exhausted 768 GiB. X274's modular tests and both conditional
projections passed on the shared input in 33358497 at afd6075, with
only standard axioms. The degree and recombination checks passed in
33358756 at 47f5d04, with wall time 207.47 s, user 153.80 s, system
13.50 s and peak process RSS 13871104 KiB. That job then exhausted
768 GiB on ClockProfileIdentity after 4947.38 s wall, 4702.61 s user
and 132.13 s system, peak process RSS 804923832 KiB. The failure
left the common identity with the original recurrence unverified.

[ClockProfileStages](../../lean-pressure/QS/Lib/ClockProfileStages.lean)
uses the triangular form of the solve. At the start of order m,
tilt and phase determine x and the provisional P. The two pivot
expressions determine the increments of z and y. Congruence of
State.complete then identifies the whole new state, including the
correction m times the z increment in P. The current is checked once
against the original order-two formula before later steps use it.
A product with zero left coefficient skips the other factor.
J.packed_eq proves equality with the original read for every order.
Steps.Valid.full, quad and mixed allow
[Identity](../../lean-pressure/QS/Proofs/ClockProfileIdentity.lean)
to check the eight residuals and both pivots once per profile from the
verified state, without recomputing all earlier solves.

[Steps](../../lean-pressure/QS/Proofs/ClockProfileSteps.lean) checks
each pair and the current separately. The [generator](../../lean-pressure/gen/clock_profile_steps.py)
uses X242's U and V to recover z = 1/U and y = V/U. The single new
data file stores only these five pairs and the current per profile,
243556 bytes together. It avoids storing the tilt, phase, complete
states, or individual terms of C or M. ORCH registered it at e9cbdc6.
The [three generator rows](REGISTER.md) include all digests. The
column plans and the seven shared polynomials are still used by
the verified downstream checks. Their sources and all X274 inputs
are unchanged. [Direct](../../lean-pressure/QS/Proofs/ClockProfileDirect.lean)
recovers the original Checked conclusions via Agrees.checked.

## Verification and handoff

The generator and an independent arithmetic comparison passed. The
[comparison](check_steps.py) reads all 22 polynomials from the generated
Lean input, checks strict monomial ordering and uses the order loop
of X258's direct implementation through the current calculation.
Every coefficient matched for both profiles. See [output](check_steps.txt).

```sh
SW_MEM_GB=2 swarm/sw run X273 lean-pressure/gen/clock_profile_steps.py
SW_MEM_GB=2 swarm/sw run X273 swarm/X273/check_steps.py
```

No local Lean builds during the workstation audit. No local run remains.
See [cluster commands and cache pins](cluster/README.md#stages) and
[axiom queries](stages.in) for the pending targeted build at a49849e.
These include both original targets, both Sylvester tests and their
projections, the bounds, and the eight callers. The Python check gives
arithmetic evidence only. Check the first failing target before
changing any input. If all pass, confirm only standard axioms and
record timings for the staged comparison including its dependencies.
