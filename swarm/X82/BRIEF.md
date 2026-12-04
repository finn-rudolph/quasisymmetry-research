# X82: pressure by X80's local method

No brief writer (the user's decision, 4 Dec): the referees' reports give the detail. This file names the problem, the
sources and the setup only.

## The problem

The candidate from X80's referee (`swarm/X80/REVIEW.md`, Important 2 and Next lanes candidate 1), in its words:
- (a) transfer X80's local proof of Question B to full-profile pressure tubes (inputs [K,B] = 0, div K = 0,
  L_K B^flat = 0 [cd3e43ce], a definite normal Hessian of Psi at a nondegenerate elliptic axis); this would settle the
  off-diagonal strain criterion with pressure [2f603818] on analytic filled tubes;
- (b) redo X80's step from the axis to the tube with the current term included;
- (c) if its obstruction coefficient is nonzero, the area condition with pressure [5c4e1065] becomes a statement
  about two functions on the axis.

## Sources

- `swarm/X80/REVIEW.md` (verdicts 1-3, Important 2, Next lanes 1) and `swarm/X80/lane/result.md` (the proof of B,
  the propagation from the axis, the single-point test; the checker `check.py`).
- `swarm/M139/REVIEW.md` and `swarm/M139/lane/result.md` (the other proof of B, on whole tori; Next lanes 1).
- `statements/area_condition_vacuum.md` (the vacuum statement both lanes answered).
- Graph facts [2f603818], [5c4e1065], [cd3e43ce], [6628b8e7], [4b61b244] (`swarm/sw facts show <id>`).

## Setup

In the repository, with the cluster. Astra (Codex), effort xhigh; cores 0-3, memory 2 GB on the workstation (heavy
computations go to the cluster); time limit 4 h from 4 Dec 16:00. Beside you: M141 (pressure census, cores 8-11), X81
(paused).
