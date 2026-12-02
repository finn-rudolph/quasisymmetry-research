+++
id = "4bdb6ed3"
title = "Degenerate-axis system: solutions with an elliptic image are circles (X62)"
kind = "side result"
group = "Degenerate-axis system"
tags = ["N", "degenerate-axis", "near-axis"]
status = "proved"
part_of = "7e947c5b|Degenerate-axis system: is every closed solution a circle?"
updated = "2026-12-01 22:15 by the record's referee of round 13's close (Claude Opus 5.5)"
statement = """
For all seven constants, a closed solution of the degenerate-axis system ([[7e947c5b|Degenerate-axis system: is
every closed solution a circle?]]) whose image mu = m + iu lies on a Euclidean ellipse (every hyperbolic circle and
ellipses meeting the boundary included) is a circle. For a_G = 0, a_F != 0 the same holds for any nondegenerate
Euclidean conic."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Euclidean ellipses, all seven constants ... proved | ACCEPTED (X62 REVIEW, verdict 15); Conic images in the stretch
sector a_G = 0, a_F != 0 ... proved | ACCEPTED (verdict 13)"""
verdict_refs = ["swarm/X62/REVIEW.md#15", "swarm/X62/REVIEW.md#13"]
note = """
On a fixed shape the speed is algebraic by the top coefficient of w Im(Phat) (degree 6 in the speed, confirmed from
Phat by the referee); residues at infinity decide. Boundary cases use X59's geodesic and constant-speed theorems.
At a_G = 0 the speed is algebraic by the top coefficient of X59's imaginary flux (5) (verdict 13): level exact, as that
identity."""
files = ["swarm/X62/lane/result.md (l. 363-425)", "swarm/X62/review/check_weights.py"]
depends_on = [
  "dd891620|Degenerate-axis system: geodesic, mirror-symmetric, constant-speed solutions are circles (X59)",
  "7ea4274c|Degenerate-axis system: second first integral J at a_G = 0 (X59)",
]
+++
