# X306 · Second equilibrium at large tilt

**PAUSED at ORCH's request.** Source revision `f6aedd6` supplies
[`QS.LargeTilt.edgeClassification : QS.LargeTilt.EdgeClassification`](../../lean-pressure/QS/Proofs/LargeTiltEndpoint.lean)
for 13 and 20. The mathematical implication from two closed kernel tests
is proved. Verification of the tests themselves and the unconditional
build and axiom check remain pending. No new or inherited `sorry` in the
checked proof, no GAP and no proposed change to the shared statement.

## Verification

- Cached builds of `QS.Lib.LargeTiltEndpointGuards` and
  `QS.Lib.LargeTiltEndpointAngular` pass. The [axiom output](conditional.txt)
  for `Endpoint.of_tests`, the elimination, the pressure transfer, the
  angular family, recurrence and pole guard lists only `propext`,
  `Classical.choice` and `Quot.sound`. The two explicit hypotheses of
  `of_tests` are `Rows.firstTest = true` and `Rows.lastTest = true`.
- A small kernel pilot of `checked (trial false 6) false 6` passes. A
  scratch run testing through 10 and 18 stopped at the local 5 GB memory
  cap. This gives no answer for either full test.
- ORCH job 33407398 uses `cd78af9` to build
  [`QS.Proofs.LargeTiltEndpointCheck`](../../lean-pressure/QS/Proofs/LargeTiltEndpointCheck.lean)
  with 256 GiB and six hours. Both closed tests and every import are
  unchanged at `f6aedd6`. The job belongs to ORCH. No local run remains.
  If a test fails, diagnose its first failing row against the pilot
  `git show e4e1ba6:swarm/X293/edge.py` and the guard identities. If the
  job stops for resources, get the actual peak and timing from ORCH
  before changing the calculation.

## Proof

Use half-indices for −2δ. Put Y = y₀, U = u, V = jv. The four free
coefficients are A = [U+V]₂/2, B = [−js]₃, T = [U−V]₆ and W = w₆.
T is the pilot's C. At the first disagreement, the
[linearized equations](../../lean-pressure/QS/Lib/LargeTiltEndpointUnique.lean)
have the two velocity rates 2 and 6, radial roots −3 and −4, angular
roots 0 and 3, and pressure-variable rate 6. Hence matching the center
and these slots gives uniqueness to any order. The pole guard follows
by factoring the norm as (U+V)(U−V) over the series domain. This avoids
the separate eighth-order norm computation. The relation dY = −12
already excludes d = 0. No dimension bound, movement or sign choice
enters the argument.

The [trial jets](../../lean-pressure/QS/Lib/LargeTiltEndpointTrial.lean)
are computed from the actual chart. The
[verification](../../lean-pressure/QS/Lib/LargeTiltEndpointFinite.lean)
substitutes them into the undivided Euler equations, including all
resonances. It checks the slots and transfers the pressure comparisons
by uniqueness. The only [scalar reductions](../../lean-pressure/QS/Lib/LargeTiltEndpointReduce.lean)
are j² = −1 and dY = −12. The three shared modules
`LargeTiltSeriesRows`, `LargeTiltSeriesJet` and `LargeTiltSeriesUnique`
come unchanged from X305 at `acffd05`, also identical at `442c041`.

The [elimination](../../lean-pressure/QS/Lib/LargeTiltEndpointGuards.lean)
uses X293's [eight comparisons](../../lean-pressure/QS/Lib/LargeTiltEndpointRows.lean)
with the frame's factor 16.

1. For A nonzero, orders 4 and 5 give Y = 16 or −3/2 and B = 0.
   The pole gives T = 0 or W = 0. The order-six equation and
   5R₁₀ + A(Y+14)R₈ have nonzero determinant for either profile and
   either pole choice. This combination cancels h identically.
2. With A zero, order six fixes W. If BT is nonzero, order nine
   gives Y = 2332/173. Orders 12 and 15 then force T = 0. With B
   zero and T nonzero, orders 12 and 18 give coprime polynomials in
   Y, contradicted by one Euclidean division.
3. Thus A = T = 0 and W = −32B². The
   [explicit angular solution](../../lean-pressure/QS/Lib/LargeTiltEndpointAngular.lean)
   has series parameter B times the degree-three monomial. It agrees
   in every order by recurrence, including the constant solution B = 0.

The short checks compute directly in Lean. No generated table or
register entry is needed. No frozen file was changed.

## Resume

After ORCH returns a successful matching check cache, run from the root

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X306 lake build QS.Proofs.LargeTiltEndpoint
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X306 lake lean scratch/X306.lean
```

The scratch module imports the proof, both checks, guards and angular
comparison. It tests the exact type and prints axioms for
`edgeClassification`, `Endpoint.Rows.first_checked`,
`Endpoint.Rows.last_checked`, `Endpoint.Rows.classify`, `Endpoint.finish`,
`Endpoint.unique` and `Endpoint.pole`. Verify only standard axioms,
update this report and return the pin to ORCH.
