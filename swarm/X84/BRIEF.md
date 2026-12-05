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
