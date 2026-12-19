# X305 — Euler arcs at the large tilt origin

**Proved.** [`QS.LargeTilt.classification : QS.LargeTilt.Classification`](../../lean-pressure/QS/Proofs/LargeTiltSeries.lean)
has only `propext`, `Classical.choice` and `Quot.sound` as axioms. No new
or inherited open lemmas remain. No GAP was found and no change to the
shared interface or a frozen statement is proposed. This replaces the
provisional [report](result_1.md).

## Verification

The Lean sources at `442c041` were unchanged at the local check revision
`f0606a2`. [The recorded checks](checks.txt) include the exact type and
axioms of the public theorem and the four data declarations.

- ORCH job 33406787 at 64 GiB stopped without a result. Job 33411289
  at 256 GiB passed the same direct `lake build QS.Data.LargeTiltSeries`
  at `768625e`. The build used 794.94 s wall time, 682.35 s user CPU,
  27.41 s system CPU and 97,574,184 KiB maximum process RSS. The data
  module and its dependencies are unchanged at the final revision.
- With that artifact installed, Lake confirmed the data target was current.
  The targeted build of `QS.Proofs.LargeTiltSeries` passed. A separate
  import checked the exact application to `Classification` and printed
  its axioms. Each of `QS.LargeTilt.Series.Data.tests`, `flow`, `pressure`
  and `verified` depends only on `propext`.
- Regenerating the single file in memory reproduced all 526,411 bytes.
  The [six-column entry](REGISTER.md) matches the draft row in
  [STATEMENTS.md](../../lean-pressure/STATEMENTS.md) byte for byte.
  [The generator](../../lean-pressure/gen/large_tilt_series.py) supplies
  the common pressure rows and the integer multipliers for nine identities.
  Retain this file. It connects a single checked evaluation of the pressure
  residual to all nine uses, including a 483-term multiplier witness.
  Lean computes the trial coefficients directly. No generated table of
  trial jets, intermediate Gröbner bases or casewise copies is needed.

For the local checks below, the scratch file contains the Lean block
in [checks.txt](checks.txt).

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X305 lake build --no-build QS.Data.LargeTiltSeries
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X305 lake build QS.Proofs.LargeTiltSeries
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X305 lake lean scratch/X305Axioms.lean
```

## Mathematical route

The input already supplies an Euler arc over an arbitrary extension field
of ℂ. This removes the change of formal coordinates in [X153 H](../X153/horizon.md).
There is no dimension bound or assumption that the arc moves.
[Uniqueness](../../lean-pressure/QS/Lib/LargeTiltSeriesUnique.lean)
compares the two arcs at the first possible disagreement. The angular
determinant has roots 4 and 7 in half-units. The linear part of pressure
kills the radial mode at 1. Thus the six coefficients
`A=u₂, B=v₂, W=b₄, J=b₇, Y=y₄, C=w₁₀` suffice.

[The trial recurrence](../../lean-pressure/QS/Lib/LargeTiltSeriesTrial.lean)
scales the series parameter by 9699690 to clear denominators.
[Direct substitution](../../lean-pressure/QS/Lib/LargeTiltSeriesFinite.lean)
checks the undivided equations, including the resonances, and transfers the
pressure rows to the actual solution. Indices through 22 suffice on every
branch. The [weighted identities](../../lean-pressure/QS/Lib/LargeTiltSeriesElim.lean)
avoid projective normalization and the Gröbner basis computations in H.

1. Put g = A²+B². The product law gives CYg = 0 by taking the relevant
   coefficient of a vanishing factor. Two odd rows imply BJ = WJ = 0.
   For Y = 0 one has g⁶ = 0. For Y ≠ 0, supposing g ≠ 0 forces C = 0.
   If J = 0 then g⁸ = 0. Otherwise B = W = 0 gives A¹⁰ = 0. Hence g = 0.
2. If A ≠ 0 then B ≠ 0 and J = 0. Now A⁷Y² = 0 forces Y = 0, and
   A⁵(W+6AB) = 0 fixes W. If A = 0 then B = J = 0 and 144W²+(dY)² = 0.
3. [The sign choice](../../lean-pressure/QS/Lib/LargeTiltSeriesClassify.lean)
   uses ±i in the embedded complex constants. It needs no division by d.
   [The model arcs](../../lean-pressure/QS/Lib/LargeTiltSeriesModels.lean)
   use r/(1−cr) with r = ±AX² or YX⁴. The six other flow equations are
   independent of w, so w can be set to zero on both sides for comparison.
   This proves H1 or H2 at all orders, including d = 0 and the constant
   solution in H2.

## Integration for ORCH

Keep the main JOBS register. Include the X305 Lean sources through
`442c041`, with exactly one copy of the [register row](REGISTER.md)
added in `e4fdb47`. Reuse the verified data artifact from 33411289.
The shared `AlgLargeTiltFrame` agrees with X293 at `318428f`.
In X293's `QS.Proofs.AlgLargeTiltInputs` add
`import QS.Proofs.LargeTiltSeries` and use the following term within
`QS.LargeTilt.Inputs`.

```lean
theorem origin : Classification := QS.LargeTilt.classification
```

The signed and endpoint inputs have separate owners. No X293 or other
lane file was edited. For the orchestrator at restart or compaction,
follow AGENTS.md and swarm/ORCH/WORKING_MEM.md, including the repository
rules, full lean/README.md, lean-pressure/README.md and current user decisions.

### Text for lean-pressure/CALCULATIONS.md

Insert after the shared signed pressure section for 13 and 20. The links
are relative to the calculation index.

```markdown
## 13 and 20. Large tilt at the origin

[The Euler arc classification](QS/Proofs/LargeTiltSeries.lean) uses
[the undivided flow and pressure checks](QS/Lib/LargeTiltSeriesFinite.lean)
through index 22 in half-units. [The generator](gen/large_tilt_series.py)
supplies the pressure coefficients and integer multipliers for
[nine identities](QS/Data/LargeTiltSeries.lean). For example, when
the index-seven coefficient of b and the index-ten coefficient of w
vanish, the index-two coefficients A and B of u and v satisfy
$(A^2+B^2)^8=0$. [The branch argument](QS/Lib/LargeTiltSeriesClassify.lean)
determines the free coefficients of H1 or H2, and
[uniqueness](QS/Lib/LargeTiltSeriesUnique.lean) fixes the whole arc.
Run `swarm/sw run X305 lean-pressure/gen/large_tilt_series.py`.
```
