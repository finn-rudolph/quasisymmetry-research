# X305 — Euler arcs at the large tilt origin

**PAUSED at ORCH's request.** Source revision `442c041` supplies
[`QS.LargeTilt.classification : QS.LargeTilt.Classification`](../../lean-pressure/QS/Proofs/LargeTiltSeries.lean).
No new or inherited `sorry` is used. The conditional proof and all nine
elimination identities pass. The unconditional theorem awaits the direct
cluster verification of two closed Boolean equalities and then its own
targeted build and axiom check. No GAP or proposed change to the shared
interface or frozen statements.

## What passed

- The cached build of `QS.Lib.LargeTiltSeriesClassify` and its dependencies.
- All nine integer multiplier identities together, including the 483-term
  mixed witness. Early pilots checked the undivided flow and the pressure
  coefficients through half-index 8. The two initial multiplier failures
  arose from terms vanishing on a branch that the generator had left in the
  multipliers. It now removes those terms and checks the same identities as Lean.
- [Conditional check](conditional.sh), reproduced by running
  `bash swarm/X305/conditional.sh` from the root. This checks the generated
  module through `Data.tests` with the exact two remaining hypotheses and
  applies the classification theorem. [Axiom output](conditional.txt) gives
  only `propext` for `Data.tests`. The two model applications, transfer
  of pressure coefficients, `classification_of` and the application to
  the concrete rows use only `propext`, `Classical.choice`, `Quot.sound`.
- Regeneration with `swarm/sw run X305 lean-pressure/gen/large_tilt_series.py`
  gives the committed [digest](REGISTER.md). ORCH registered the row on
  this branch. No common or frozen source was edited.

## Mathematical route

The [indicial calculation](../../lean-pressure/QS/Lib/LargeTiltSeriesUnique.lean)
compares the two arcs at the first possible disagreement. The angular
determinant has roots 4 and 7. The pressure derivative at the origin
removes the radial mode at 1. Thus the six coefficients
`A=u₂, B=v₂, W=b₄, J=b₇, Y=y₄, C=w₁₀` suffice. This works over every
field extension of ℂ. X293 supplies the Euler arc, so no change of formal
coordinates, dimension hypothesis or assumption of motion is needed.

[Trial coefficients](../../lean-pressure/QS/Lib/LargeTiltSeriesTrial.lean)
are computed from the shared flow. The scale 9699690 on the series parameter
clears denominators. [Direct substitution](../../lean-pressure/QS/Lib/LargeTiltSeriesFinite.lean)
checks even the resonant equations before transferring pressure. All
pressure indices through 22 are kept. There are no generated jet tables.

Write g = A²+B². The product in the interface implies CYg = 0 by taking
the indicated coefficient of whichever factor vanishes. The weighted
identities of [Tests](../../lean-pressure/QS/Lib/LargeTiltSeriesElim.lean)
avoid projective charts and Gröbner basis normalization.

- BJ = WJ = 0. For Y = 0 obtain g⁶ = 0. Otherwise if g ≠ 0, C = 0.
  With J = 0 obtain g⁸ = 0. With J ≠ 0, B = W = 0 gives A¹⁰ = 0.
- Hence g = 0. For A ≠ 0, B ≠ 0 and J = 0, so A⁷Y² = 0. Now
  A⁵(W+6AB) = 0. For A = 0 obtain B = J = 0 and 144W²+(dY)² = 0.
- Factor over the embedded complex constants to choose a sign without
  dividing by A or d. [The models](../../lean-pressure/QS/Lib/LargeTiltSeriesModels.lean)
  use r/(1−cr) with r = ±AX² or YX⁴. The w equation can be dropped on
  both sides of the comparison. The equations for the six other variables
  are independent of w. This includes d = 0 and the constant solution.

## Calculation index entry for 13 and 20

**Large tilt at the origin.** [The common Euler arc classification](QS/Proofs/LargeTiltSeries.lean)
uses [the undivided recurrence check](QS/Lib/LargeTiltSeriesFinite.lean)
and [nine weighted polynomial identities](QS/Data/LargeTiltSeries.lean).
[The generator](gen/large_tilt_series.py) supplies pressure rows through
half-index 22 and integer multipliers. [The application](QS/Lib/LargeTiltSeriesClassify.lean)
forces the free coefficients of H1 or H2. The largest identity gives
(A²+B²)⁸ = 0 when J = C = 0.

## Resumption

Follow the repository AGENTS.md instructions on resumption or compaction.
For the orchestrator begin with swarm/ORCH/WORKING_MEM.md, the repository
rules, full lean/README.md, lean-pressure/README.md and the current user
decisions. X305 uses rules/lean/PROOF_LANE.md, BRIEF.md and INBOX.md.

ORCH submitted [series](cluster/README.md) at `768625e` as job 33406787.
The data module and all of its dependencies are unchanged at `442c041`.
The two pending direct checks in `QS.Data.LargeTiltSeries` are
`flow : testThrough (trial 22) 22 = true` and
`pressure : checkRows rows (trial 22) = true`. Wait for ORCH's log and
matching artifacts before any further large calculation. If they pass,
with the cache in place run from the worktree root

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X305 lake build QS.Proofs.LargeTiltSeries
printf 'module\nimport QS.Proofs.LargeTiltSeries\n#print axioms QS.LargeTilt.classification\n' > lean-pressure/scratch/X305Axioms.lean
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X305 lake lean scratch/X305Axioms.lean
```

Record the results here and notify ORCH via the lane status. X293 can
replace `Inputs.origin` by `QS.LargeTilt.classification` at integration.
