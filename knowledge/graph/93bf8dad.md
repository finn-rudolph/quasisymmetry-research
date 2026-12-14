+++
id = "93bf8dad"
title = "Selection of angular QS circles in a force-free one-turn product"
kind = "side result"
group = "Two flux surfaces"
tags = ["MHS", "constr", "QS"]
status = "proved"
updated = "2026-12-13 18:50 by the graph merge of round 23 (Claude Opus 5.5)"
statement = """
In a nonvanishing force-free one-turn product, B solenoidal on a disk times a circle of magnetic time of period T_0
for X = B/|B|^2, any finite nested family of smooth section circles around a chosen centre can be realized as angular
QS levels of one smooth filling iff each circle passes the linewise or translated-profile test of M183 A.4, including
its sign and zero-pairing alternatives. The primitive helicity is fixed by the field and the section circle. Each
present time harmonic l nu on a transverse circle has winding l M. An even action-time reflection about a continuous
origin forces M = 0 for every such circle."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
8. A.1-4 ACCEPTED (38-118), smooth one-turn product K only, both versions. ... 9. C1, C2 and the reflection first test
ACCEPTED (M183 REVIEW, Verdicts 8-9; graph text 8-10, proved, ACCEPTED)"""
verdict_refs = ["swarm/M183/REVIEW.md#8-9", "swarm/M183/REVIEW.md#Relation to the graph"]
note = """
The test: nu(k' - beta_sigma)/(MG + NI) > 0, or k' = beta_sigma if MG + NI = 0; in resonance any nonconstant linewise
strength works. In the product class all transforms equal the integer linking number and shear vanishes. Helicity
locking (item 10) is ACCEPTED only with uniform convergence to a rotational reference and a marking-preserving
comparison; the unqualified homology inference is rejected as an argument."""
files = [
  "swarm/M183/result.md (sections 1-2)",
  "swarm/M183/brief/first_test.md",
  "swarm/M183/brief/reflection_check.txt",
]
depends_on = [
  "caa0259d|Angular QS, resonance and common time profiles on one torus (X145)",
  "5a3f3149|Angular action, axial regularity and phase periods",
]
+++
Compare [[3bb84886|Simultaneous analytic selection of finitely many vacuum tori (X140)]] and
[[e51972a2|Analyticity, intersections and finiteness of individual vacuum tori (X140)]].
