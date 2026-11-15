# X17 working memory

Status: ACTIVE, 2026-11-15. Read README, SEARCH_INSTRUCTIONS, mission,
vacuum_U_background, X15 result/theorem/symmetric_geometry/tail_geometry/
linear_modes/NOTES, and the X15 referee entry in the required order.
All writes are confined to X17; Python only via swarm/sw run X17; parent
alone syncs. No active computation yet.

Goal: decide the exceptional symmetric data on U where X15's rank
criterion fails at every level, or give an honest precise reduction.
The criterion is sufficient, not yet known necessary for germ rigidity.
Finite tails and projected low-jet nonsymmetry must be distinguished.

Round 1 plan:
- Parent: exact parametric ranks, beginning with structured translation
  profiles and targeted degeneracies rather than another random scan.
- translation subagent: analytic V(B) rigidity/exceptional profiles for
  B=(H_x,H_y,b), including generalized modes.
- structural subagent: finite-determinacy and the distinction between
  all-order rank failure, inverse-limit solutions, and harmless tails.
- screw subagent: rotation/screw special data and screw-axis families.
- One heavy job at a time, coordinated by parent; all output under runs/.

Established inputs: X15's exact 3L+14-dimensional tail family gives the
characteristic-zero rank upper bound at every symmetric U jet. A modular
nonzero minor of that size therefore proves exact Q equality. Modular
rank failure alone does not prove characteristic-zero failure.

Next: parameterize special harmonic profiles, build a reusable rank/
low-strain projection diagnostic, then follow any actual rank loss.

## Round 1 notable result: Exc cap U is nonempty (proved)

`theorem.md` proves an explicit analytic symmetric background has a
non-Killing linearized solution with nonzero BASE strain to every order.
Let w=H+iP be inverse of integral exp(-(t^2-(1+i)^2)/2)dt, w(0)=1+i,
q=w'=exp((w^2-(1+i)^2)/2). Then chi=z+H, K=partial_z,
v_x+i v_y=-i conjugate(w)/(2q), v_z=P, f=-zP/2.
G(0)=2,W(0)=4. Direct complex derivatives prove div v=0,S_vB=0,
B.v=P/2,Delta f=0. Thus rank criterion fails at EVERY L>=6.
This is a hand proof, not a finite scan or truncation tail.

`profile_scan.py` finished its initial structured translation scan;
ordinary powers/exp/quadratic-cubic gave no new exceptional U points.
Outputs `runs/profile_scan.*`. Parent now builds rational Taylor/rank
and second-order nonlinear compatibility checks for the inverse-Gaussian
background. Subagents independently audit and pursue nonlinear terms.
