+++
id = "eb8bf9bd"
title = "Constant-curvature solutions of levels <= 4 at M126's control data are Killing (X64)"
kind = "side result"
group = "(R4), (R5)"
tags = ["N", "vacuum", "near-axis"]
status = "proved"
part_of = "85a384b9|(R4^hel): non-Killing solutions of levels <= 4 other than the four helical points (M132)"
updated = "2026-12-02 20:30 by the graph merge of round 14's close (Claude Opus 5.5)"
statement = """
At M126's rational helical Killing constants (h_F, h_FF, omega_F, omega_G, l_FF, l_FG, l_GG) = (-4/5, -616/125, 3/10,
-1/5, -11241/700, 2/5, 1/2), with K conj(g) - conj(K) g = -14i/5 (W|_Gamma = 28/5) and |K| = 1 along the axis, every
complex analytic solution of (L2), C3 = 0, w11 = 0 with K conj(K) Q conj(Q) != 0 is Killing (z(s) constant). Xi_4 is
not used."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Constant curvature at the control data ... Only C3 and w11 enter, not Xi_4, which makes the statement stronger. Rerun
(1 s); my re-implementation (review/curv_general.py, own derivation code, mod 65537) gives the unit ideal on the open
branch at the same point (curv_control_point.txt). ACCEPTED (exact, characteristic 0). Scope: one point ... (X64
REVIEW, verdict 8)"""
verdict_refs = ["swarm/X64/REVIEW.md#8"]
note = """
Exact characteristic-0 elimination in r = (a + b)/2 and its jets (resultants coprime in Q(r)[x], degree-preserving
specialisation), read line by line and rerun. Referee extension, CLAIM (mod 65537, at these constants and at one
random constant point; verdict 9): with |K| and W free, the sub-branch c = d is Killing for every (|K|, W), and
non-Killing constant-|K| solutions can exist at most at finitely many (|K|, W) (unit ideals on two random lines)."""
files = ["swarm/X64/lane/curvature_exact.py", "swarm/X64/review/curv_general.py",
         "swarm/X64/review/curv_control_point.txt", "swarm/X64/review/curv_cd_branch.txt",
         "swarm/X64/review/curv_slices.txt"]
depends_on = ["64f35a61|M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form)"]
+++
- At P*'s constants the statement fails: P* has constant curvature
  ([[42a45e8c|P*: a real elliptic non-Killing stellarator-symmetric solution of levels <= 4 that fails level 5
  (M132)]]). At level 5 constant curvature is rigid at all constants: [[90f798f4|(R5) for constant curvature:
  solutions of levels <= 5 with constant curvature are Killing (X73)]].
- Open at this point (X64 REVIEW, open question 2): the finitely many (|K|, W) left by the referee's extension; a
  five-variable basis (r, x, y, |K|, W), beyond 5 GB.
