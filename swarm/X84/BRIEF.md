# X84: P3 at h_F != 0, the uniform programme for (T) on the h_F != 0 tree

No brief writer (the user's decision, 4 Dec): X83's brief, notes and review give the detail. This file names the
problem, the decisions taken, the sources and the setup only.

## The problem

P3 (`rounds/R16/STRATEGY.md`), the uniform programme for (T), carried on from X83 on the tree restricted to h_F != 0.
On that tree the log-regular branch is closed (X83, `swarm/X83/REVIEW.md` verdict 1); the open frontier is the
irregular generic-position nodes G (p = 1 with 0 < m <= 1, the p > 1 conics, the tie) and the non-generic node I. The
review describes two routes, both in scope; choose the order yourself:
- route B, the G nodes: first m = p = 1 (omega_F = 4, l_FG = -2 omega_G), where E log r = -3 makes r vary, so the
  varying-residue device of verdict 1 applies; then the transverse rows on the two unforced conics; then the tie with
  its (4 - omega_F) term;
- route C, node I: surfaces and non-generic primes through one distinguished prime of a dominant two-position
  projection, with a degree bound and C7-type exclusions using one independent position residue.

## Decision taken

Route A of the review (the user, 4 Dec): P3 is rescoped to h_F != 0. The target is (T) at h_F != 0 (for (N): real h_F < 0); h_F = 0
is out of scope. P3's failure test is applied to the h_F != 0 tree only, comparing the open frontier before and after
the lane (the review's count: 9 nodes before X83, 8 after).

## Sources

- `swarm/X83/REVIEW.md`: Summary, verdicts 1 and 3, "Errors and overstatements", "Relation to the graph",
  "Open questions", "Stop criterion: significance and routes around it", "Next steps".
- `swarm/X83/BRIEF.md` (its Reading list holds for this lane too), `result.md`, `NOTES.md`, `tree.md`, `wall.md`, and
  its scripts (the wall resultant code: `wall_reduced.py`, `wall_resultants.py`, `wall_exceptional.py`).
- `swarm/X78/REVIEW.md` (addenda of 4 Dec), `swarm/X78/critical_faces.md`, `irregular_position.md`,
  `irregular_ties.md`.
- `rounds/R16/STRATEGY.md`, P3.

## Setup

In the repository, with the cluster. Astra (Codex), effort max (the user's choice). Cores 0-7, memory 3 GB on the
workstation; heavy steps go to the cluster. Time limit 4 h from the launch. Beside you: X81 (paused, cores 12-15).

## Continuation (5 Dec 01:53, the orchestrator)

The first session ended at its context limit after 92 min (report now `result_1.md`) and was refereed
(`REVIEW.md`). This session continues the same problem for the time left: from 5 Dec 01:53 to 04:17 (2.4 h).
- Task: the remaining threefold configurations at the generic position prime, in the order and with the stop rule of
  `REVIEW.md`, Next steps 1; the review's open question 1 and `result_1.md`'s "Ideas not pursued".
- Use the referee's engine `review/eng.py` as the second engine for every closing determinant.
- Read the review's "Errors and overstatements" first: the frontier on the h_F != 0 tree is 3 nodes, and the inputs
  are lighter than `result_1.md` says.
- Write small steps to disk as you go (the first session lost its context at 92 min).
- Write your report to `result.md` (a new file).

## Second continuation (5 Dec 03:16, the orchestrator)

The second session stopped at 02:30 by the per-node stop rule at the stationary conic (report now `result_2.md`).
Its referee (`REVIEW_2.md`) found the stop premature: both roots at (2, 7/5) fail tangency at q^6. The session
resumes for the time left of the 4 h: from 5 Dec 03:16 to 05:04 (1.8 h).
- The stop rule, restated as in `REVIEW_2.md`: count a node's descendants only after carrying each one full
  transverse layer beyond the layer that created it.
- Order (`REVIEW_2.md`, the recommendation): region I uniformly (F and L as indeterminate coefficients; it also
  covers the forced stationary-quadratic family); then the three tie lines and omega_F = 4; then the intermediate
  affine pair.
- Second engine: `review/c2/own_conic.py` (and `review/eng.py`).
- Write your report to `result.md` (a new file); small steps to disk as you go.
