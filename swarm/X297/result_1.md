# X297 · Linear examples for 27 and 28 · provisional

**PAUSED at ORCH's request.** ORCH owns cluster job 33411350 on
`df4893c` and will resume this lane with the results. All local runs
have ended. The proofs at `b860c7b` are internally checked conditional
on the two kernel computations below. No mathematical GAP identified.
No frozen file changed, no proposed statement changes and no new
`sorry` lemmas.

## Per statement

- **27.** [QS.ClockLinearExample.dimension](../../lean-pressure/QS/Proofs/ClockLinearExample.lean)
  gives the first existential at A² = 112/85 subject to verification
  of `lower_rows`. [The witness](../../lean-pressure/QS/Proofs/IndependentClockDimension_witness.lean)
  combines it with X303's `QS.IndependentExample.witness`.
- **28.** [QS.ClockLinearExample.exclusion](../../lean-pressure/QS/Proofs/ClockLinearExample.lean)
  gives the first existential at A² = 5308912/2419885 subject to
  verification of `lower_rows` and `upper_rows`.
  [The witness](../../lean-pressure/QS/Proofs/IndependentClockExclusion_witness.lean)
  combines it with X296's `QS.ClockQuadraticExample.independent`.
- Both source proofs use the actual [checks](../../lean-pressure/QS/Proofs/ClockLinearExampleChecks.lean).
  The cluster job must verify them before the final build and axiom
  checks. The conditional assembly has no inherited open dependencies.

## Argument

The [geometry](../../lean-pressure/QS/Proofs/ClockLinearExampleGeometry.lean)
uses the signed conic frequency w = −n/2. The existing conic Riccati
and norm formulas apply at ratio −2. An auxiliary conic with the same
curvature and tilt supplies the differential chart. Interchanging
its orbit coordinates changes the speed from −n to n and produces
both real pairs. The linear amplitude is positive at both parameters,
the cubic is nonzero on the lift, and the linear sine vanishes at zero.
Recovering k² from the first cosine proves algebraicity at **every**
center, since the two clocks coincide.

The [common formulas](../../lean-pressure/QS/Lib/ClockLinearExample.lean)
use [X165's profiles](../X165/examples.txt) directly. The
[input proof](../../lean-pressure/QS/Proofs/ClockLinearExampleInputs.lean)
checks the actual sources, torsion, speed and reciprocal factors.
X296's conic reduction and X264's scaled substitution suffice for
the vanishing rows. No generated table is needed.

For the two failures in 28, a single point with **k = 2n** suffices.
At this parameter k² sweeps across [1/2,1], which contains 4n².
After eliminating z² and substituting k = 2n, the
[nonzero check](../../lean-pressure/QS/Proofs/ClockLinearExampleSound.lean)
tests that every remaining exponent of n is 3 modulo 4 and that the
rational factor after replacing n⁴ by (56/243)²/A² is nonzero. This
tests the actual columns at a common point without the source's
Laurent coefficient argument or a numerical evaluation.

## Checks and resumption

Targeted cached builds of `QS.Lib.ClockLinearExample`,
`QS.Proofs.ClockLinearExampleGeometry`,
`QS.Proofs.ClockLinearExampleSound` and
`QS.Proofs.ClockLinearExampleInputs` passed. Both local degree-two
kernel checks passed. In scratch/X297Conditional.lean I gave the two
Boolean equalities as hypotheses of the relevant lemmas and assembled
both frozen witnesses. The combined conditional theorem reports only
`propext`, `Classical.choice` and `Quot.sound`.

After ORCH reports success and supplies the matching cache, run

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X297 lake build QS.Proofs.IndependentClockDimension_witness QS.Proofs.IndependentClockExclusion_witness QS.Tests.IndependentClockInterfaces
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X297 lake lean scratch/X297Audit.lean
```

The audit file is ready locally. It checks both witness roots and
the contributing lemmas. Leave the combined audit to ORCH. The sync
helper cannot write the worktree index inside the sandbox and the
outside request failed. I committed the named paths via approved Git
commands and ran `swarm/sw sync X297` for lane state.

Carry AGENTS.md forward. ORCH resumes from swarm/ORCH/WORKING_MEM.md,
the repository rules and both complete Lean guides, including memory,
generated data and pressure decisions.
