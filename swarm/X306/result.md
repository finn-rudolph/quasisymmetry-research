# X306 · Second equilibrium at large tilt

**Proved in Lean.** [`QS.LargeTilt.edgeClassification`](../../lean-pressure/QS/Proofs/LargeTiltEndpoint.lean)
has exactly the type [`QS.LargeTilt.EdgeClassification`](../../lean-pressure/QS/Lib/AlgLargeTiltEdge.lean).
The proof covers every allowed coefficient field, both signs of j,
both exceptional profiles and the constant arc. No open lemmas, new
or inherited `sorry` dependencies, GAPs or proposed statement changes.

## Checks

- ORCH [job 33407398](../../rounds/R24/cluster_out/X306_endpoint/endpoint_33407398.txt)
  passed `lake build QS.Proofs.LargeTiltEndpointCheck` at `cd78af9` in
  `lean-pressure/`. The [two direct kernel checks](../../lean-pressure/QS/Proofs/LargeTiltEndpointCheck.lean)
  use only `propext`. The cluster run supersedes the earlier local
  attempt stopped at the 5 GB scheduling cap. No calculation was split.
- The [targeted build and axiom checks](verification.txt) passed at
  `01df8d2`, with the same pressure sources as `f6aedd6`. Lake reused
  the returned cache and built `QS.Proofs.LargeTiltEndpoint`. The
  exact-type example passed. The root, finite transfer, elimination,
  recurrence, pole and angular comparison use only `propext`,
  `Classical.choice` and `Quot.sound`. These are internal checks.
  The combined package audit and comparator remain with ORCH.

## Proof and simplifications

Write Y = y₀, U = u, V = jv and index coefficients by the Euler field
−2δ. The [first-disagreement calculation](../../lean-pressure/QS/Lib/LargeTiltEndpointUnique.lean)
gives rates 2 and 6 for U+V and U−V, roots −3 and −4 for the radial
block, roots 0 and 3 for the angular block, and rate 6 for w. Matching
the center and the four coefficients A = [U+V]₂/2, B = [−js]₃,
T = [U−V]₆ and W = w₆ therefore determines every coefficient.
T corresponds to C in X293's pilot.

Factoring the norm as (U+V)(U−V) over the series domain replaces the
order-eight norm calculation. Since dY = −12, the pole condition gives
A = 0, T = 0 or W = 0. The separate hypothesis d ≠ 0 is redundant.
The argument uses no dimension assumption or movement hypothesis.

The [recurrence](../../lean-pressure/QS/Lib/LargeTiltEndpointTrial.lean)
proposes two jets from the shared chart. Lean checks the undivided Euler
equations and all four coefficients through the applicable orders,
including the resonances. The [transfer lemma](../../lean-pressure/QS/Lib/LargeTiltEndpointFinite.lean)
then identifies their pressure coefficients with those of the given
arc. The only [scalar reductions](../../lean-pressure/QS/Lib/LargeTiltEndpointReduce.lean)
are j² = −1 and dY = −12. The two jets and the
[eight pressure comparisons](../../lean-pressure/QS/Lib/LargeTiltEndpointRows.lean)
are computed directly in Lean. No generated table is needed.

1. For A nonzero, orders 4 and 5 give Y = 16 or −3/2 and B = 0.
   The combination 5R₁₀ + A(Y+14)R₈ cancels h. Together with R₆ this
   gives a nonsingular system in A³ and whichever of T,W remains.
   The [determinant proof](../../lean-pressure/QS/Lib/LargeTiltEndpointGuards.lean)
   covers both Y values and both choices from the pole condition.
2. With A zero, R₆ fixes W. If BT is nonzero, order 9 fixes Y = 2332/173.
   Orders 12 and 15 then force T = 0. For B zero and T nonzero, orders
   12 and 18 give coprime polynomials in Y. One Euclidean division
   gives a linear equation whose root fails the quadratic.
3. Hence A = T = 0 and W = −32B². The [angular model](../../lean-pressure/QS/Lib/LargeTiltEndpointAngular.lean)
   agrees in every order by recurrence. Its series parameter is
   `PowerSeries.monomial 3 B`, giving the constant solution when B = 0.

## Integration

For the common input to 13 and 20, import `QS.Proofs.LargeTiltEndpoint`
and use `QS.LargeTilt.edgeClassification` for `Inputs.endpoint` in X293's
`QS.Proofs.AlgLargeTiltInputs`. The shared frame and edge match X293
at `e4e1ba6`. The shared `LargeTiltSeriesRows`, `LargeTiltSeriesJet` and
`LargeTiltSeriesUnique` match X305 at `acffd05` and `442c041`. Keep one
copy of each and the main branch's JOBS register. No frozen file was
edited. Follow [AGENTS.md](../../AGENTS.md) at handoff and restart.
