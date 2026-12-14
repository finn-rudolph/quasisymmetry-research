# Lean proof lane M193 · Reduce the cost of the largest pressure row

Read `rules/lean/PROOF_LANE.md`, the conventions in `lean/README.md` and
[the separate build guide](../../lean-pressure/README.md). Use
`swarm/sw lean-pressure M193` for Lean, `swarm/sw run M193` for Python.
Your changes belong to this worktree and the new pressure project.
The existing vacuum project stays intact.

## Assignment

Find and prove a faster or lower-memory way of checking the actual identity
behind `QS.RowLift.row_N`. This is the row called N in X151, unrelated to
the vacuum theorem (N). The baseline, replay commands, corrections and
suggested approaches are in [M190](../M190/result.md) and
[the original measurements](../M190/first_pass.md), especially the
block-size experiment and the discussion of guards. The final data are
in `QS/Data/`. The direct replay uses `lean4lean --import` with a plain export.
See the [M190 brief](../M190/BRIEF.md), [M191](../M191/result.md) and the
[companion 19 plan](../../rounds/R24/formalization/companions.md)
for scope and provenance. Use X151 and X162's sources and reviews.

First estimate whether a smaller algebraic identity is available. Choose
the most promising route, using M190's proposed cancellations, reduced jets
or a better argument of your own. Implement it for the real row. Preserve
the original mathematical inputs, all guards and conclusion. Verify that
the new proof applies to the same data. Keep the input derivation from the
physical equations as a separate obligation. No extra hypothesis or change
to a companion, a frozen file or the original M190 benchmark.

## Deliverables

- A reusable proof in Lean and an exact, intentionally corrupted negative
  control. All small proofs in this assignment are allowed. Follow the data
  and register rules. Prefer files prefixed `RowLiftAlt` to avoid collisions.
- A like-for-like comparison with the baseline. Measure generation, total
  CPU and wall time, peak memory, largest single check, resulting export and
  independent replay separately. Account for everything needed to use the
  result, including any recombination of smaller certificates. Record the
  exact revisions, inputs, commands and hashes. Use [M191's replay scripts](../M191/replay/)
  if useful. Ask ORCH for larger runs where justified.
- Report regressions and inconclusive results. Recommend a replacement only
  if the measurements justify it and the mathematical equivalence is proved.
  Run `swarm/sw lean-pressure M193 check.sh`. Commit named project paths
  and run `swarm/sw sync M193` for the lane files.

## Setup

Opus xhigh, 12-15, 4 GB, worktree `~/Code/mhd_wt/M193`. Time limit
4 hours from 2026-12-14 02:36 EST.
