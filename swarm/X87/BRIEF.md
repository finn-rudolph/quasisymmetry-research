# X87: level 6 with pressure on classes (X85's review, Next steps 1)

No brief writer: a follow-up on X85's problem (`rules/ORCH.md`, a continuation), and X85's review gives the detail.
This file names the problem, the decisions taken, the sources and the setup only.

## The problem

`swarm/X85/REVIEW.md`, Next steps 1 (open question 3), in X85's setting (X28's pressure hierarchy, particular beta
branch, eta nu != 0; M23's variables):
- extend the referee's exporter `swarm/X85/review/indep_rows.py` to level 6 (what it needs: the review's "Tools and
  techniques" 3), and validate it on the known level-6 failures: X31's point and M23's G0 curves ([1c5c866f]);
- compute the level-6 new-constant matrix and its orbit ranks by the variation method (`review/indep_level5.py`) for
  variable curvature: is level 6 again constancy of explicit rational functions?
If this closes with time left, start Next steps 2, (R6_p) on algebraic orbits, with the pole table only (curvature
poles and zeros on an algebraic orbit at level 6; the X73 [58f63063] / X75 [c398917b] route; the review's "Tools and
techniques" 1 and 2 are the tools).

## Decisions taken

- Pressure (R5) is false at level 5 ([1c5c866f]; M23 Theorem 7), so a pressure rigidity chain runs at level 6.
- (CC_p) is ACCEPTED at level 5 (X85): constant curvature on an arc is closed; only varying curvature is open.
- Not your task: X82's branch question (does every analytic full-profile tube lie on X28's particular branch?), the
  rank-5 stratum (X85 open question 2), other branches (nu = 0, eta = 0, resonant beta).

## Sources

- `swarm/X85/REVIEW.md` (all of it; "Tools and techniques", "Open questions" and "Next steps" first) and its scripts
  in `swarm/X85/review/`.
- `swarm/X85/result.md`, `level5_structure.md`, `constant_curvature.md`, `NOTES.md`, and `swarm/X85/BRIEF.md` (its
  Sources hold here too: `swarm/M23/theorem.md`, `swarm/M23/engine_p.py`).
- Graph facts [1c5c866f], [58f63063], [c398917b].

## Setup

In the repository, with the cluster. Astra (Codex), effort max. Cores 8-11, memory 4 GB on the workstation; heavy
steps go to the cluster. Time limit 4 h, from 5 Dec 10:01. Write small steps to disk as you go. Beside you: X86
(cores 0-7, until about 12:27); X81 paused (cores 12-15).
