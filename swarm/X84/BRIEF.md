# X84: (T) at h_F != 0, the irregular generic-position nodes (route B of X83's review)

No brief writer (the user's decision, 4 Dec): X83's brief, notes and review give the detail. This file names the
problem, the decision taken, the sources and the setup only.

## The problem

Route B of `swarm/X83/REVIEW.md` ("Stop criterion: significance and routes around it", 2), in its words: the
irregular G nodes at h_F != 0. First m = p = 1 (omega_F = 4, l_FG = -2 omega_G), where E log r = -3 makes r vary, so
the varying-residue device of the review's verdict 1 applies (X83's third idea). Then the transverse rows on the two
unforced conics, then the tie with its (4 - omega_F) term.

## Decision taken

Route A (the user, 4 Dec): P3 is rescoped to h_F != 0. The target is (T) at h_F != 0 (for (N): real h_F < 0); h_F = 0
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

In the repository, with the cluster. Astra (Codex), effort ultra (the user's choice). Cores 0-7, memory 3 GB on the
workstation; heavy steps go to the cluster. Time limit 4 h from the launch. Beside you: X81 (paused, cores 12-15).
