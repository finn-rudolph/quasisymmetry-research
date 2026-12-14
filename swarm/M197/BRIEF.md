# Lean proof lane M197 · An exact eight-row determinant in Lean

Use `rules/lean/PROOF_LANE.md`, `lean/README.md` for conventions and
[the pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure M197`. Use `swarm/sw run M197` for Python.
Keep the vacuum project intact.

## Assignment

Run the medium exact test in [M191 §5](../M191/result.md#5-follow-up-experiments)
for companion 34, [776ed0e6](../../knowledge/graph/776ed0e6.md). Read
X155/determinant, X155/REVIEW, X155/checks and check_det.py. See the
[measurement plan](../../rounds/R24/formalization/implementation.md#early-replay-and-measurement-loop)
and the [M191 proof and replay](../M191/result.md).

Compare a direct computation and a factored or truncated one on the same
actual eight-row determinant at one jet. Use a nontrivial case from X155.
Preserve the mathematical inputs, signs, derivative conventions and conclusion.
Prove the link to the input and the recombination in Lean. Aim for reusable
symbolic lemmas on the path to the full argument. Explain what the single
case checks, which lemmas apply generally, and what is still required for
the general proof. Leave all paper statements and their imports untouched.

## Deliverables

Use `QS/Lib/` and `QS/Tests/` modules prefixed `AngularEight`. All small proofs
in scope are allowed. Follow the data and register conventions if needed.
Use ordinary kernel proofs, independent exact controls and a deliberately
altered input with a failing check. Seek a faster or smaller proof where
measurements show a bottleneck. Count the supporting lemmas and recombination.
Distinguish generation, clean and warm build cost, checker time and independent
replay. Give bytes, peak memory, elapsed and CPU time, with censored results
clearly marked. Prepare a reproducible comparator challenge for the actual
target, commands, input hashes, revision and replay results. Report resource
limits and request larger runs where justified.

Run `swarm/sw lean-pressure M197 check.sh`. Commit named project files and
use `swarm/sw sync M197` for the lane files.

## Setup

Opus xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/M197`. Time limit
4 hours from 2026-12-14 03:30 EST.
