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
