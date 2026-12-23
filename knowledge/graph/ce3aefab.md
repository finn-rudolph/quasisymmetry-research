+++
id = "ce3aefab"
title = "Transported first and second pairs over conic axes at third order"
kind = "lemma"
group = "Fourth-order jets"
tags = ["near-axis", "pressure", "MHS"]
status = "proved"
updated = "2026-12-23 09:04 by the graph merge of round 25 (Claude Opus 5.5)"
statement = """
In the disk of [[b29712d1|Real toroidal-flux disk, transport and ten necessary pressure rows]] with free transform
derivative j_2 let K = A + sqrt(A^2-1) cos 2 omega(l-l_0), A > 1, sigma = (D log k)/omega, tau = J - omega/K, n != 0.
A nonzero first or second transported pair satisfies Q_2 = C_32 = Q_3 = 0 only for the second pair at n = ±omega or
the first pair at n = ±2 omega, never both pairs, and in each of the four cases such solutions exist. With j_2 = 0
these are, at n = omega, an active second pair for every (A,I_2,n) with 2A I_2^2 != 1, at n = -omega a curve of conics
with free second pair, at n = -2 omega the first-pair family of [[bec5ac7b|Closed embedded P4 axes with an active
early pair]], and at n = 2 omega a surface with active first pair."""

[[evidence]]
level = "exact"
grade = "accepted in outline"
verdict = """
Theorem F, completeness on conics: a nonzero pair passes the three rows only in these four cases; never both pairs. |
accepted in outline ... existence of the four pair families ... ACCEPTED (M277 REVIEW, verdicts 2a, 2b)"""
verdict_refs = ["swarm/M277/REVIEW.md#Verdicts", "swarm/M277/REVIEW.md#Relation to the graph"]
note = """
Existence is exact over Q and checked on X162's rows. The exclusion of all other frequency ratios was completed by the
referee. The runs with both pairs have one engine."""
files = ["swarm/M277/pairs.md", "swarm/M277/pairs_analyze.txt", "swarm/M277/pair_parts.txt"]
depends_on = ["b29712d1|Real toroidal-flux disk, transport and ten necessary pressure rows"]
+++
At j_2 = 0 this is the graph's P4. A third convention that also imposes the next radial equation is a CLAIM (M277
REVIEW, verdict 2c).
