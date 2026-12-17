# X297 · Witnesses 27 and 28 proved

Both frozen witnesses passed the [targeted checks](checked.txt) at
`df9a1a1`, with Lean sources unchanged since `b860c7b`. There are no
new or inherited open obligations, mathematical GAPs, frozen file
edits or proposed statement changes. This supersedes the
[provisional report](result_1.md).

- **27 proved.** [QS.ClockLinearExample.dimension](../../lean-pressure/QS/Proofs/ClockLinearExample.lean)
  gives the first existential at A² = 112/85 with zero pressure jets,
  positive Gc and an active first pair even where its sine vanishes.
  [QS.IndependentClockDimension_witness.proof](../../lean-pressure/QS/Proofs/IndependentClockDimension_witness.lean)
  combines it with X303's `QS.IndependentExample.witness`.
- **28 proved.** [QS.ClockLinearExample.exclusion](../../lean-pressure/QS/Proofs/ClockLinearExample.lean)
  gives the first existential at A² = 5308912/2419885 with positive
  pressure slope and both index-one pairs active.
  [QS.IndependentClockExclusion_witness.proof](../../lean-pressure/QS/Proofs/IndependentClockExclusion_witness.lean)
  combines it with X296's `QS.ClockQuadraticExample.independent`.

## Argument and stronger conclusions

The [geometry](../../lean-pressure/QS/Proofs/ClockLinearExampleGeometry.lean)
uses the signed conic frequency w = −n/2. The Riccati and norm formulas
apply at ratio −2. An auxiliary conic with the same curvature and tilt
supplies the differential chart. Interchanging its orbit coordinates
changes the speed from −n to n and gives both real pair laws. Recovering
k² = A + b₁₁/V from the first cosine proves algebraicity over both
clock fields at **every real center**. The clocks coincide since gn = 1.

The [common formulas](../../lean-pressure/QS/Lib/ClockLinearExample.lean)
evaluate [X165's profiles](../X165/examples.txt) directly. The
[input proof](../../lean-pressure/QS/Proofs/ClockLinearExampleInputs.lean)
accounts for the actual torsion, speed, reciprocal factors and both
pairs before reconstruction. X296's conic reduction and X264's scaled
substitution check the vanishing rows. No new generated files are
needed. The inherited [6,907-byte input](../../lean-pressure/QS/Data/ClockQuadraticExample.lean)
for 28(b) supplies X296's root polynomial and parameter values. It
contains no intermediate shapes or reconstructed rows.

For 28(a), **both C₄₂ and Q₄ are nonzero at every point with k = 2n**.
At this parameter k² sweeps across [1/2,1], which contains 4n². This
gives a common point for the two failures. After eliminating z² and
specializing k = 2n, the [nonzero test](../../lean-pressure/QS/Proofs/ClockLinearExampleSound.lean)
checks that every remaining exponent of n is 3 modulo 4. Substituting
n⁴ = (56/243)²/A² then gives n³ times a nonzero rational for each
scaled column C₄₂ and C₄₀. Finally Q₄ = 3n C₄₀. This replaces the
source's argument from individual Laurent coefficients.

## Verification

ORCH job 33411350 built [QS.Proofs.ClockLinearExampleChecks](../../lean-pressure/QS/Proofs/ClockLinearExampleChecks.lean)
at `df4893c` and ran [checks.lean](checks.lean). The
[cluster log](../../rounds/R24/cluster_out/X297_rows/rows_33411350.txt)
at integration revision `1889766` matches the delivered log. Both
direct kernel calculations passed. Their inputs and proofs are
unchanged. The build took 674.37 s wall, 575.31 s user and 59.47 s
system with peak process RSS 43,754,564 KiB.

With the matching cache, both witness roots and the interface test
built successfully. All eleven [axiom queries](audit.lean) returned
only `propext`, `Classical.choice` and `Quot.sound`. Both commands
exited 0. To reproduce from the checkout root with the cache installed,

```sh
mkdir -p lean-pressure/scratch
cp swarm/X297/audit.lean lean-pressure/scratch/X297Audit.lean
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock \
  swarm/sw lean-pressure X297 lake build QS.Proofs.IndependentClockDimension_witness \
  QS.Proofs.IndependentClockExclusion_witness QS.Tests.IndependentClockInterfaces
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock \
  swarm/sw lean-pressure X297 lake lean scratch/X297Audit.lean
```

The combined audit belongs to ORCH. Keep the main JOBS register at
integration. The sandbox blocks index writes by the sync helper. I
committed the named paths via approved Git commands before syncing.
Carry AGENTS.md forward. ORCH resumes from swarm/ORCH/WORKING_MEM.md,
the repository rules and both complete Lean guides including memory,
generated data and pressure decisions.
