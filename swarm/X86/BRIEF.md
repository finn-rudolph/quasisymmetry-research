# X86: (T) at h_F != 0, the intermediate affine pair at p = 1 (lane 1 of X84's third review)

No brief writer: a follow-up on X84's problem (`rules/ORCH.md`, a continuation), and X84's reviews give the detail.
This file names the problem, the decisions taken, the sources and the setup only.

## The problem

Lane 1 of `swarm/X84/REVIEW_3.md`, Next steps 1: the mechanical loci of the last coarse node of the threefold half of
(T) at h_F != 0, the intermediate affine pair at p = 1, each from an existing script:
- open question 1(b): the equal-rate charts with S = (4/3) K_0 A^3/T as an extra column;
- open questions 2(b), 2(c): U = 0 or V = 0, and the two normal factors, by augmented three-normal charts;
- open question 1(a): r = 1 at m < 1/2 by a weighted blow-up in (r - 1, z, A, T), first at m = 1/3, then uniformly.
If these close with time left, go on to the hard loci (lane 2 there: open questions 2(a) and 1(c)).

## Decisions taken

- P3 is rescoped to h_F != 0 (the user, 4 Dec; route A of `swarm/X83/REVIEW.md`).
- The stop rule as restated in `swarm/X84/REVIEW_2.md`: count a node's descendants only after carrying each one full
  transverse layer beyond the layer that created it.
- The ratios F/(VL) = 1 and -1/3 at 1 < p < 2 are checked separately (a referee-sized check beside you); not your task.

## Sources

- `swarm/X84/REVIEW_3.md` (all of it; "Open questions" and "Next steps" first), `REVIEW_2.md`, `REVIEW.md`.
- `swarm/X84/result.md`, `result_2.md`, `result_1.md`, `NOTES.md`, `intermediate.md` and the templates the review
  names (`critical_singular_forcing.py`, `critical_augmented.py`).
- `swarm/X84/BRIEF.md` (its Sources hold here too).
- Second engines: `swarm/X84/review/c3/A_own.py` (p = 1 chart), `review/c2/own_conic.py`, `review/eng.py`.

## Setup

In the repository, with the cluster. Astra (Codex), effort max. Cores 0-7, memory 3 GB on the workstation; heavy
steps go to the cluster. Time limit 4 h, from 5 Dec 08:27. Write small steps to disk as you go (X84's first session
lost its context at 92 min). Beside you: the X84 ratio check (Opus, cores 8-11); X81 paused (cores 12-15).

## Continuation (5 Dec 13:20, 2 h)

K0 != 0 at the four rate points left open in `REVIEW_1.md` (the K0 section): (-1, 0) and (0, -1), by a third-order
test; the two points of the exceptional fibre 2r^2 + 11r - 3 = 0, where K0 != 0 forces z^2 ~ A (a weighted chart with
z, g, r - x of order sqrt(A)). Check the kappa terms in a second engine. Time limit 2 h from 5 Dec 13:20.
